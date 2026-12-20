// Copyright (c) 2026 Phil Hunt

#include <pybind20/pybind20.h>

#include "remap.h"

#include "pc/Path/_Path.hpp"
#include "pc/Path/loc.hpp"

PYBIND11_MODULE(lib, m) {

    py::class_<PathTypeHint> _path_hint(m, "Path", py::module_local());
    _path_hint.attr("__module__") = py::cast(".Path");

    py::class_<_Path>(m, "_Path")
        .def(py::init<py::object>())
        .def_static("_parse", &_Path::_parse)
        .def_static("_posix", &_Path::_posix)
        .def("seg", &_Path::seg, 
            py::arg("i") = -1,
            "seg(self, i: int = -1) -> str\n"
            "--\n\n"
            "Returns segment of path split by '/'\n"
            "(Ignores last slash)"
        )
        .def("__str__", &_Path::__str__)
        .def("__repr__", &_Path::__str__)
        .def("__fspath__", &_Path::__str__)
        .def("__truediv__", &_Path::operator/)
        .def_readonly("path", &_Path::path)
        .def_readonly("wpath", &_Path::wpath)
        .def_property_readonly("children", &_Path::_iter<fs::directory_iterator>)
        .def_property_readonly("descendants", &_Path::_iter<fs::recursive_directory_iterator>)
        .def_property_readonly("ext", &_Path::ext)
        .def_property_readonly("size", &_Path::size)
        .def_property_readonly("name", &_Path::name)
        .def_property_readonly("exists", &_Path::exists)
        .def_property_readonly("is_file", &_Path::is_file)
        .def_property_readonly("is_dir", &_Path::is_dir);

    py::class_<_loc>(m, "_loc")
        .def(py::init<>())
        .def_property_readonly("temp", &_loc::get_temp)
        .def_property_readonly("script", &_loc::get_script)
        .def_property_readonly("cache", &_loc::get_cache);
    
    m.attr("loc") = py::cast(_loc());

}
