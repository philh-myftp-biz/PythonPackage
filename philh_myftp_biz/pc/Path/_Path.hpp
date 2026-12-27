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

#include "stru.h"
#include "remap.h"

class _Path : public fs::path { public:

    str path;
    str wpath;

    void _init() {
        fs::path::operator=(fs::path(path));
        if (is_dir() && !path.empty() && path.back() != '/') {
            path.push_back('/');
            fs::path::operator=(fs::path(path));
        }
        wpath = stru::replace<str>(path, "/", "\\");
    }

    _Path(py::object raw_path) {
        path = _parse(raw_path);
        _init();
    }

    _Path(fs::path fspath) {
        path = fspath.lexically_normal().generic_string();
        _init();
    }

    static str _parse(pyobj path_obj) {
        str path_str = py::str(path_obj).cast<str>();
        return fs::path(path_str)
            .lexically_normal()
            .generic_string();        
    }

    _Path operator/(const pyobj& rhs_) const {
        str rhs = _parse(rhs_);
        if (!rhs.empty() && rhs.front() == '/')
            rhs = rhs.substr(1);
        return _Path(fs::path(*this) / rhs);
    }

    template <typename Iter>
    vector<_Path> _iter() const {
        try {
            vector<_Path> out;
            for (const auto& entry : Iter(*this, fs::directory_options::skip_permission_denied)) {
                out.emplace_back(entry.path());
            }
            return out;
        } catch (const std::filesystem::filesystem_error& e) {
            errno = e.code().value()
                ? e.code().default_error_condition().value()
                : ENOENT;
            PyErr_SetFromErrnoWithFilename(PyExc_FileNotFoundError, this->path.c_str());
            throw py::error_already_set();
        }
    }

    str name() const {
        if (is_file()) {
            return stem().string();
        } else if (is_dir()) {
            return filename().string();
        }
        return "";
    }

    str ext() const {
        str _ext = stru::erase<str>(extension().string(), ".");
        return stru::lower(_ext);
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

    optional<size_t> size() const {
        if (is_file())
            return fs::file_size(*this);
        return nullopt;
    }

    str seg(int i = -1) const {
        
        size_t end = path.length();
        if (end > 0 && path[end-1] == '/') end--;
        
        std::stringstream ss(path.substr(0, end));
        
        vector<str> parts;
        str line;
        while (std::getline(ss, line, '/')) {
            if (!line.empty())
                parts.push_back(line);
        }

        if (i < 0)
            i += static_cast<int>(parts.size());
        
        return parts[i];        
    }

    str __str__() const {
        return path;
    }

};
