// Copyright (c) 2026 Phil Hunt

#pragma once

#include <pybind20/pybind20.h>
#include <string>
#include <sstream>
#include <iomanip>
#include <stdexcept>
#include <cctype>

#include "remap.h"

namespace hex {

    // Convert any pickleable Python object into a hex string
    str encode(pyobj value) {
        // Call dill.dumps(value) to get bytes object
        py::bytes py_bytes = import("dill").attr("dumps")(value);
        
        // Convert Python bytes to C++ str
        str binary_str = py_bytes;
        
        std::ostringstream oss;
        oss << std::hex << std::setfill('0');
        for (unsigned char c : binary_str) {
            oss << std::setw(2) << static_cast<int>(c);
        }
        return oss.str();
    }

    str encode(const str& value) {
        return encode(py::str(value));
    }

    // Convert hexadecimal string back into the original Python value
    py::object decode(const str& value) {
        if (value.length() % 2 != 0)
            throw std::invalid_argument("Hex string must have an even length");

        // Convert hex string to raw binary string data
        str bytes;
        bytes.reserve(value.length() / 2);
        
        try {
            for (size_t i = 0; i < value.length(); i += 2) {
                str byte_string = value.substr(i, 2);
                char byte = static_cast<char>(std::stoi(byte_string, nullptr, 16));
                bytes.push_back(byte);
            }
        } catch (const std::exception&) {
            throw std::invalid_argument("String contains invalid hexadecimal characters");
        }
        
        // Reconstruct Python bytes object and pass to dill.loads()
        py::bytes py_bytes(bytes);
        return import("dill").attr("loads")(py_bytes);
    }

    // Check if string is a structurally valid hexadecimal dump
    bool valid(const str& string) {
        if (string.empty() || string.length() % 2 != 0)
            return false;
        
        for (char c : string) {
            if (!std::isxdigit(static_cast<unsigned char>(c)))
                return false;
        }
        return true;
    }

}

