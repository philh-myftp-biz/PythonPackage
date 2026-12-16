// Copyright (c) 2026 Phil Hunt

#include <pybind20/pybind20.h>
#include <string>

#include "remap.h"

class UnconsumingIO { public:

    py::object _stream;
    str _buffer;

    UnconsumingIO(py::object stream) {
        
        if (py::isinstance<py::str>(stream)) {
            py::object cls = import("io").attr("StringIO");
            stream = cls(stream);
        }
        
        this->_stream = stream;
        this->_buffer = "";
    
    }

    void write(const str& data) {
        _stream.attr("write")(data);
    }

    void write(const py::bytes& data) {
        py::str sdata = data.attr("decode")("utf-8", "ignore");
        this->write(sdata.cast<str>());
    }

    str _read(py::object size = py::none()) {
        py::object raw = _stream.attr("read")();
        str data = "";

        if (py::isinstance<py::bytes>(raw))
            raw = raw.attr("decode")("utf-8", "ignore");
        
        if (py::isinstance<py::str>(raw))
            data = raw.cast<str>();

        _buffer += data;
        return data;
    }

    str read(py::object size = py::none()) {
        
        (void)_read(size);

        if (size.is_none())
            return _buffer;

        size_t sz = size.cast<size_t>();
        if (sz >= _buffer.length()) {
            return _buffer;
        } else {
            return _buffer.substr(0, sz);
        }

    }

};

PYBIND11_MODULE(uio, m) {

    py::class_<UnconsumingIO>(m, "UnconsumingIO")
        .def(py::init<py::object>(), py::arg("stream"))
        .def("write", py::overload_cast<const str&>(&UnconsumingIO::write))
        .def("write", py::overload_cast<const py::bytes&>(&UnconsumingIO::write))
        .def("_read", &UnconsumingIO::_read, py::arg("size") = py::none())
        .def("read", &UnconsumingIO::read, py::arg("size") = py::none());

}
