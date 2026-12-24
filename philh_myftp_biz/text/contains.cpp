// Copyright (c) 2026 Phil Hunt

#include <pybind20/pybind20.h>
#include <pybind20/stl.h>
#include <string>
#include <vector>
#include <algorithm>
#include <cctype>

#include "remap.h"

// Helper function to lowercase a string
str to_lower(str s) {
    std::transform(s.begin(), s.end(), s.begin(), [](unsigned char c) {
        return std::tolower(c);
    });
    return s;
}

// Check if string contains ANY of the values
bool any(
    str s, 
    vector<str> values, 
    bool case_sensitive = false
) {
    if (!case_sensitive) {
        s = to_lower(s);
        for (auto& v : values) {
            v = to_lower(v);
        }
    }

    for (const auto& v : values) {
        if (s.find(v) != str::npos) {
            return true;
        }
    }
    return false;
}

// Check if string contains ALL of the values
bool all(
    str s, 
    vector<str> values, 
    bool case_sensitive = false
) {
    if (!case_sensitive) {
        s = to_lower(s);
        for (auto& v : values) {
            v = to_lower(v);
        }
    }

    for (const auto& v : values) {
        if (s.find(v) == str::npos) {
            return false;
        }
    }
    return true;
}

PYBIND11_MODULE(contains, m) {

    m.def("any", &any, 
        "Check if string contains any of the values",
        py::arg("string"), 
        py::arg("values"), 
        py::arg("case") = false
    );

    m.def("all", &all, 
        "Check if string contains all of the values",
        py::arg("string"), 
        py::arg("values"), 
        py::arg("case") = false
    );

}
