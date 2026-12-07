#pragma once

#include <string>
#include <vector>
#include <iostream>
#include <sstream>
#include <array>
#include <algorithm>
#include <iterator>
#include <iomanip>
#include <memory>
#include <functional>
#include <optional>
#include <string_view>
#include <pybind20/stl.h>

#include <magic_enum/magic_enum_all.hpp>
#include <subprocess.hpp>
#include <json.hpp>
#include <hwinfo/hwinfo.h>
#include <stru.h>
#include <remap.h>

#include <pc/hardware/device.h>

#ifdef WINDOWS
    #include <HardView/Headers/SMART/SMART.hpp>
#endif

struct HardDrive : public Device {

    static vector<HardDrive> search() {
        vector<HardDrive> _hdds;

        for (const auto& dsk : hwinfo::getAllDisksClean()) {
            _hdds.push_back(HardDrive(
                "?", // Tower
                "?", // COnn
                -1, // Slot
                dsk.serial_number() // SN
            ));
        }

        return _hdds;
    }

    //===============================================================================
    // Init

    str Tower;
    str Conn;
    str SN;
    int Slot;

    void* cached_hDevInfo = nullptr; 

    HardDrive(
        str Tower,
        str Conn,
        int Slot,
        str SN
    ) {
        this->Tower = Tower;
        this->Conn = Conn;
        this->Slot = Slot;
        this->SN = py::bytes(SN).attr("decode")("latin1").cast<str>();
        this->_ps_prepend = "Get-PhysicalDisk -SerialNumber '" + SN + "' | Select -First 1 ";
    }

    //===============================================================================
    // hwDisk

    using optDisk = optional<hwinfo::Disk>;

    mutable optDisk _cached_disk = nullopt; 

    optDisk hwDisk() const {
        if (!_cached_disk.has_value()) {
            for (const auto& dsk : hwinfo::getAllDisksClean()) {
                if (stru::match_str_nc(this->SN, dsk.serial_number())) {
                    _cached_disk = dsk;
                    break;
                }
            }
        }
        return _cached_disk;
    }

    //===============================================================================
    // ID

    int GetID() const override {
        size_t id = std::hash<str>{}(SN);
        return static_cast<int>(id);
    }

    //===============================================================================
    // Name

    str GetName() const override {
        std::ostringstream oss;
        oss << std::setfill('0') << std::setw(2) << Slot << "-" << Tower;
        oss << " [" << Index() << ", " << SN << "]";
        return oss.str();
    }

    //===============================================================================
    // Connected

    bool GetConnected() const override {
        return hwDisk().has_value();
    }

    //===============================================================================
    // Index

    int Index() const {
        return GetConnected() ? hwDisk()->id() : -1;
    }

    //===============================================================================
    // FriendlyName

    str GetFriendlyName() const override {
        if (!GetConnected()) return "";

        str model = hwDisk().has_value() ? hwDisk()->model() : "";

        return _powershell().value("FriendlyName", model);
    }

    void setFriendlyName(str name) {
        if (!GetConnected()) return;
        _powershell("| Set-PhysicalDisk -NewFriendlyName '" + name + "'");
    }

    //===============================================================================
    // HealthReport

    str GetHealthReport() const override {

        str SerialNumber = "N/A";
        str Model = "N/A";
        str Status = "Missing";
        
        if (GetConnected()) {
            SerialNumber = SN;
            Model = hwDisk()->model();
            switch (GetHealthStatus()) {
                case HEALTHY: Status = "Healthy";
                case WARNING: Status = "Warning";
                case NOTGOOD: Status = "NotGood";
                default: Status = "Unknown";
            }
        }

        std::ostringstream msg;
        msg << "SERIAL NUMBER: " << SerialNumber << "\n";
        msg << "MODEL........: " << Model << "\n";
        msg << "STATUS.......: " << Status << "\n";

        return msg.str();
    }

    //===============================================================================
    // Health

    HealthStatus GetHealthStatus() const override {
        if (!GetConnected()) return MISSING;
        if (GetTemperature().value_or(0) >= 55.0f) return WARNING;

        #ifdef WINDOWS
            json data = _powershell("");
        
            if (data.value("Usage", "") == "Retired" ||
                _powershell("| Get-Disk").value("IsOffline", false)
            ) return STOPPED;

            str status = data.value("HealthStatus", "Unknown");
            if (status == "Healthy")   return HEALTHY;
            if (status == "Warning")   return WARNING;
            if (status == "Unhealthy") return NOTGOOD;
            
            return UNKNOWN;
        #else
            auto [exit_code, out_buf, err_buf] = sp::capture_run("smartctl", {
                "-H", 
                ("/dev/sd" + str(1, 'a' + hwDisk()->id()))
            });
            return (exit_code == 0 && out_buf.to_string().find("PASSED") != str::npos) 
                ? HEALTHY 
                : NOTGOOD;
        #endif
    }

    void setHealthStatus(HealthStatus status) {
        switch (status) {

            case RUNNING:
                _powershell("| Get-Disk | Set-Disk -IsOffline $False");
                _powershell("| Set-PhysicalDisk -Usage 'Auto-Select'");
                break;
            
            case STOPPED:
                _powershell("| Get-Disk | Set-Disk -IsOffline $True");
                _powershell("| Set-PhysicalDisk -Usage 'Retired'");
                break;

            default:
                PyErr_SetString(PyExc_NotImplementedError, me::enum_name(status).data());
                throw py::error_already_set();
            
        }
    }

    //===============================================================================
    // Temperature

    virtual optional<float> GetTemperature() const override {
        if (!GetConnected()) return nullopt;

        #ifdef WINDOWS
        try {
            smart_reader::SmartReader reader(Index());
            if (!reader.IsValid())
                return nullopt;

            int temp = reader.GetTemperature();
            if (temp > 0)
                return static_cast<float>(temp);
        } catch (const std::exception& e) {
            if (!stru::has_str<str>(e.what(), "Error: 50"))
                throw;
        }
        #endif

        return nullopt;
    }

    //===============================================================================

};
