// Copyright (c) 2026 Phil Hunt
#pragma once

#include <string>
#include <vector>
#include <iostream>
#include <algorithm>
#include <sstream>
#include <iomanip>
#include <optional>
#include <unordered_set>

#include "pciutils/pciutils.hpp"
#include <hwinfo/hwinfo.h>
#include <remap.h>

#include <pc/hardware/device.h>

struct PCIeCard : public Device {

    static vector<PCIeCard> search() {
        vector<PCIeCard> cards;
        for (auto& dev : pciutils::get_devices()) {
            PCIeCard card(
                dev.vendor_id,
                dev.device_id
            );
            card._cached_dev = std::move(dev);
            cards.push_back(std::move(card));
        }        
        return cards;
    }

    //===============================================================================
    
    int Slot; // 0, 1, 2, 3, 4, ...
    int Lanes; // 1, 4, 16
    str Name;
    int VendorID;
    int DeviceID;

    str GetName() const override { return this->Name; }

    //===============================================================================

    PCIeCard(
        int VendorID,
        int DeviceID,
        int Slot = -1,
        int Lanes = -1
    ) {
        this->VendorID = VendorID;
        this->DeviceID = DeviceID;
        this->Slot = Slot;
        this->Lanes = Lanes;
        this->Name = "Slot " + std::to_string(Slot) + " [x" + stru::zfill(2, Lanes) + "]";
    }

    //===============================================================================
    // pci_card

    mutable optional<pciutils::pci_card> _cached_dev;
    
    pciutils::pci_card* pci_card() const {

        if (!_cached_dev) {

            for (auto& dev : pciutils::get_devices()) {
                if (DeviceID == dev.device_id &&
                    VendorID == dev.vendor_id
                ) {
                    _cached_dev = std::move(dev);
                    break;
                }
            }

        }
        
        return _cached_dev ? &(*_cached_dev) : nullptr;
    }

    //===============================================================================
    // FriendlyName

    str GetFriendlyName() const {
        pciutils::pci_card* card = pci_card();
        if (card != nullptr
            && !card->vendor_name.empty()
            && !card->device_name.empty()
        ) return card->vendor_name + " " + card->device_name;
        return {};
    }

    //===============================================================================
    // Link

    str GetLink() const override {

        std::ostringstream msg;
        pciutils::pci_card* card = pci_card();
        
        if (card != nullptr) {
            msg << "https://admin.pci-ids.ucw.cz/read/PC/";
            msg << std::hex;
            msg << card->vendor_id << "/";
            msg << card->device_id << "/";
        }

        return msg.str();
    }

    //===============================================================================
    // ID
    
    int GetID() const override {
        return this->Slot;
    }

    //===============================================================================
    // Connected
    
    bool GetConnected() const override {
        return pci_card() != nullptr;
    }
    
    //===============================================================================

};
