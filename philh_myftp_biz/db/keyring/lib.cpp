// Copyright (c) 2026 Phil Hunt

#include <pybind20/pybind20.h>
#include <pybind20/stl.h>

#include "ring.hpp"
#include "key.hpp"

Key Ring::getKey(str name) {
    return {this, name};
}

PYBIND11_MODULE(lib, m) {

    auto T = py::module_::import("types").attr("GenericAlias");

    py::class_<Ring>(m, "Ring")
        .def(
            py::init<str>(),
            py::arg("name")
        )
        .def_static(
            "__class_getitem__",
            [T](pyobj item) {
                return T(py::type::of<Ring>(), item);
            }
        )
        .def("Key", &Ring::getKey)
        .def_readonly("name", &Ring::name)
        .def("__getitem__", &Ring::getKey);

    py::class_<Key>(m, "Key")
        .def_static(
            "__class_getitem__",
            [T](pyobj item) {
                return T(py::type::of<Key>(), item);
            }
        )
        .def("save", &Key::save)
        .def("read", &Key::read)
        .def("delete", &Key::delete_)
        .def_readonly("ring", &Key::ring)
        .def_readonly("name", &Key::name)
        .def_property_readonly("exists", &Key::exists);

}
