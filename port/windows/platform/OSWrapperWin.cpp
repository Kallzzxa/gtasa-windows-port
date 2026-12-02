// The Windows counterpart of Code/Android/OSWrapperInt.cpp: the same unity build of the OS wrapper, keeping the files
// that work on MinGW POSIX (main loop, files, threads, timing, the LIB_ layer) and swapping the Android-specific ones
// for SDL.cpp.
#include "../../../src/OSWrapper/OS_AND/ANDDebug.cpp"
#include "../../../src/OSWrapper/OS_AND/ANDFile.cpp"
#include "../../../src/OSWrapper/OS_AND/ANDGamepad.cpp"
#include "../../../src/OSWrapper/OS_AND/ANDLanguage.cpp"
#include "../../../src/OSWrapper/OS_AND/ANDMain.cpp"
#include "../../../src/OSWrapper/OS_AND/ANDMovie.cpp"
#include "../../../src/OSWrapper/OS_AND/ANDSystem.cpp"
#include "../../../src/OSWrapper/OS_AND/ANDThread.cpp"
#include "../../../src/OSWrapper/OS_AND/ANDTiming.cpp"
#include "../../../src/OSWrapper/OS_BASE/LIB/LIBZipFile.cpp"
#include "../../../src/OSWrapper/OS_BASE/LIB/LIBInput.cpp"
#include "../../../src/OSWrapper/OS_BASE/LIB/LIBStringUtils.cpp"
#include "../../../src/OSWrapper/OS_AND/BUILD/jnilibs/nv_file/nv_file.cpp"
#include "SDL.cpp"
