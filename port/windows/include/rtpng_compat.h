// Force-included into rtpng.cpp, which declares libpng's API by hand with bionic's longjmp signature.
#pragma once

#include <setjmp.h>

static inline void rtpng_longjmp(long int *env, int value)
{
    longjmp(*(jmp_buf *)env, value);
}

#define longjmp rtpng_longjmp
