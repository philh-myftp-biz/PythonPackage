// Copyright (c) 2026 Phil Hunt

#include <pybind20/pybind20.h>

#include "text/hex/hex.hpp"
#include "remap.h"

PYBIND11_MODULE(lib, m) {

    m.def("encode", py::overload_cast<pyobj>(&hex::encode),
        "Convert any pickleable object into a string",
        py::arg("value")
    );

    m.def("decode", &hex::decode,
        "Convert hexadecimal string back into original value",
        py::arg("value")
    );

    m.def("valid", &hex::valid,
        "Check if string is a valid hexadecimal dump layout",
        py::arg("string")
    );

    m.attr("PickleErrors") = py::make_tuple(
        py::handle(PyExc_ValueError),
        py::handle(PyExc_TypeError),
        py::handle(PyExc_AttributeError),
        py::handle(PyExc_EOFError),
        py::handle(PyExc_IndexError),
        py::handle(PyExc_KeyError),
        import("pickle").attr("UnpicklingError")
    );

}
