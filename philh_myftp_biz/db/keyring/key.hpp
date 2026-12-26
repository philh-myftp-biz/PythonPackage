// Copyright (c) 2026 Phil Hunt

#pragma once

#include <pybind20/pybind20.h>
#include <optional>
#include <string>

#include "text/hex/hex.hpp"
#include "remap.h"

struct Ring;

struct Key {

    pyobj kr;

    Ring* ring;
    str name;

    py::kwargs _base_kw;

    Key(Ring* ring, str name) {
        this->kr = import("keyring");
        this->ring = ring;
        this->name = name;
        _base_kw["service_name"] = ring->rname;
        _base_kw["username"] = hex::encode(name);
    }

    void save(pyobj value) {
        kr.attr("set_password") (**_base_kw,
            py::arg("password") = hex::encode(value)
        );
    }

    optional<pyobj> read() {
        pyobj result = kr.attr("get_password") (**_base_kw);
        if (!result.is_none())
            return hex::decode(result.cast<str>());
        return nullopt;
    }

    bool exists() {
        return !kr.attr("get_password") (**_base_kw).is_none();
    }

    void delete_() {
        if (exists())
            kr.attr("delete_password") (**_base_kw);
    }

};
