// Copyright (c) 2026 Phil Hunt

#include <pybind20/pybind20.h>
#include <pybind20/stl.h>
#include <string>
#include <vector>
#include <algorithm>
#include <cctype>

#include "stru.h"
#include "remap.h"

// Helper function to lowercase a string
void to_lower(
    str& s,
    vector<str>& values
) {
    s = stru::lower(s);
    for (auto& v : values) {
        v = stru::lower(v);
    }
}

// Check if string contains ANY of the values
bool any(
    str s, 
    vector<str> values, 
    bool case_sensitive = false
) {
    if (!case_sensitive)
        to_lower(s, values);
    for (const auto& v : values) {            
        if (stru::has_str(s, v))
            return true;
    }
    return false;
}

// Check if string contains ALL of the values
bool all(
    str s, 
    vector<str> values, 
    bool case_sensitive = false
) {
    if (!case_sensitive)
        to_lower(s, values);
    for (const auto& v : values) {
        if (!stru::has_str(s, v))
            return false;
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
