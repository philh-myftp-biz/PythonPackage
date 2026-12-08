// Copyright (c) 2026 Phil Hunt

#include <pybind20/pybind20.h>
#include <string>
#include <mutex>
#include <iostream>

#include "remap.h"

#include <httplib.h>
#include <NetIF.hpp>

class _IP { public:

    std::string LAN() {

        vector<std::string> addrs = gmlc::netif::getInterfaceAddressesV4();

        if (addrs.empty()) return "";

        for (const auto& ip : addrs) {
            if (ip == "127.0.0.1") continue;
            if (ip.rfind("169.254.", 0) == 0) continue;
            return ip;
        }

        return "";
    }

    std::string WAN() {
        
        httplib::Client cli("http://api.ipify.org");

        auto res = cli.Get("/");
        if (res && res->status == 200) {
            return res->body;
        }

        return "";
    }

};

