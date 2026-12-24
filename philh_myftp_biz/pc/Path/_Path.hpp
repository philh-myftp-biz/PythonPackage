// Copyright (c) 2026 Phil Hunt

#include <pybind20/pybind20.h>
#include <pybind20/stl.h>
#include <pybind20/stl/filesystem.h>
#include <string>
#include <algorithm>
#include <filesystem>
#include <optional>
#include <iostream>
#include <vector>
#include <sstream>

#include "remap.h"

class _Path : public fs::path { public:

    std::string path;
    std::string wpath;

    _Path(fs::path p) : _Path(py::cast(p)) {}

    _Path(py::object raw_path) {

        path = _parse(raw_path);
        path = _posix(path);

        wpath = path;
        std::replace(wpath.begin(), wpath.end(), '/', '\\');
        
        fs::path::operator=(fs::path(path));

    }

    static str _parse(pyobj path_obj) {

        str fpath;
        
        // Duck-type extraction to inspect custom python types
        if (py::hasattr(path_obj, "path")) {
            fpath = path_obj.attr("path").cast<str>();
        
        } else if (py::hasattr(path_obj, "as_posix")) {
            fpath = path_obj.attr("as_posix")().cast<str>();
        
        } else {
            fpath = py::str(path_obj).cast<str>();
        }

        return fpath;    
    }

    static str _posix(str fpath) {

        if (fpath.empty())
            fpath = ".";

        fpath = fs::absolute(fpath)
            .lexically_normal()
            .generic_string();

        if (fpath.size() >= 2 && fpath.compare(fpath.size() - 2, 2, "/.") == 0)
            fpath.pop_back();

        // Handle trailing slash rules if targeting a directory
        std::error_code ec;
        if (fs::is_directory(fpath, ec) && (fpath.empty() || fpath.back() != '/'))
            fpath += '/';

        return fpath;
    }

    _Path operator/(const py::object& rhs) const {        
        fs::path lhs(*this);
        return _Path(lhs / _parse(rhs));
    }

    template <typename Iter>
    vector<_Path> _iter() const {
        try {
            vector<_Path> out;
            for (const auto& entry : Iter(*this)) {
                out.emplace_back(entry.path());
            }
            return out;
        } catch (const std::filesystem::filesystem_error& e) {
            errno = ENOENT;
            PyErr_SetFromErrnoWithFilename(PyExc_FileNotFoundError, this->path.c_str());
            throw py::error_already_set();
        }
    }

    std::string name() {
        if (is_file()) {
            return stem().string();
        } else if (is_dir()) {
            return parent_path().filename().string();
        }
        return "";
    }

    std::string ext() {
        std::string _ext = extension().string();
        if (!_ext.empty() && _ext.front() == '.')
            _ext.erase(0, 1);
        std::transform(_ext.begin(), _ext.end(), _ext.begin(), ::tolower);
        return _ext;
    }

    bool exists() const {
        std::error_code ec;
        return fs::exists(*this, ec);
    }

    bool is_file() const {
        std::error_code ec;
        return fs::is_regular_file(*this, ec);
    }

    bool is_dir() const {
        if (!path.empty() && path.back() == '/')
            return true;
        std::error_code ec;
        return fs::is_directory(*this, ec);
    }

    optional<size_t> size() {
        if (is_file())
            return fs::file_size(*this);
        return nullopt;
    }

    str seg(size_t i = -1) {
        
        size_t end = path.length();
        if (path[end-1] == '/') end--;
        
        std::stringstream ss(path.substr(0, end));
        
        vector<str> parts;
        str line;
        while (std::getline(ss, line, '/')) {
            if (!line.empty())
                parts.push_back(line);
        }

        if (i < 0) i += parts.size();
        
        return parts[i];        
    }

    std::string __str__() const {
        return path;
    }

};
