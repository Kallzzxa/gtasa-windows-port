// Stub for Linux <sys/syscall.h> used only by ANDThread.cpp for CPU affinity.
#pragma once

#include <sys/types.h>

#ifndef __NR_sched_getaffinity
#define __NR_sched_getaffinity 0
#endif
#ifndef __NR_sched_setaffinity
#define __NR_sched_setaffinity 1
#endif

static inline pid_t gettid(void)
{
    return 0;
}

static inline long syscall(long number, ...)
{
    (void)number;
    return 0;
}
