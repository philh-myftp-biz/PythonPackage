// Copyright (c) 2026 Phil Hunt

#include <pybind20/pybind20.h>

#include "ring.hpp"
#include "key.hpp"

Key Ring::getKey(str name) {
    return {this, name};
}

PYBIND11_MODULE(lib, m) {

    py::class_<Ring>(m, "Ring")
        .def(
            py::init<str>(),
            py::arg("name")
        )
        .def("Key", &Ring::getKey)
        .def_readonly("name", &Ring::name)
        .def("__getitem__", &Ring::getKey);

    py::class_<Key>(m, "Key")
        .def("save", &Key::save)
        .def("read", &Key::read)
        .def("delete", &Key::delete_)
        .def_readonly("ring", &Key::ring)
        .def_readonly("name", &Key::name)
        .def_property_readonly("exists", &Key::exists);

}
