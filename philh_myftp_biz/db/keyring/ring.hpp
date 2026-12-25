// Copyright (c) 2026 Phil Hunt

#pragma once

#include <string>

#include "text/hex/hex.hpp"
#include "remap.h"

struct Key;

struct Ring {

    str rname = "philh.myftp.biz/";
    str name;

    Ring(str name) {
        this->name = name;
        this->rname += hex::encode(name);
    }

    Key getKey(str name);
    
};
