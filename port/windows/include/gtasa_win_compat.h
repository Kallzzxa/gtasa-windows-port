// Force-included (-include) into every unit of the Windows (MinGW i686) build.
// Provides transitive standard headers from the Android NDK plus tiny POSIX shims for MinGW.
#pragma once

#include <direct.h>
#include <float.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <time.h>

typedef uint8_t u_int8_t;
typedef uint16_t u_int16_t;
typedef uint32_t u_int32_t;
typedef uint64_t u_int64_t;

// MinGW's mkdir() takes 1 argument; POSIX/Android code passes (path, mode).
static inline int gtasa_win_mkdir(const char *path, int mode)
{
    (void)mode;
    return _mkdir(path);
}
#define mkdir(path, mode) gtasa_win_mkdir((path), (mode))

// POSIX localtime_r -> Windows localtime_s
#ifndef localtime_r
static inline struct tm *gtasa_win_localtime_r(const time_t *timer, struct tm *buf)
{
    return localtime_s(buf, timer) == 0 ? buf : NULL;
}
#define localtime_r(timer, buf) gtasa_win_localtime_r((timer), (buf))
#endif

// POSIX bzero if anything uses it
#ifndef bzero
#define bzero(ptr, len) memset((ptr), 0, (len))
#endif
