# Native 32-bit Windows build (MinGW i686): SDL2 + ANGLE (OpenGL ES 2.0 on Direct3D 11) + OpenAL Soft.
# src/ is shared with the matching build and isn't changed.
cmake_minimum_required(VERSION 3.16)
project(gtasa-windows C CXX)

set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_EXTENSIONS ON)
if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE RelWithDebInfo)
endif()

get_filename_component(ROOT ${CMAKE_CURRENT_SOURCE_DIR}/../.. ABSOLUTE)
set(DEPS ${CMAKE_CURRENT_SOURCE_DIR}/deps)

set(SDL2_ROOT ${DEPS}/sdl2/SDL2-2.32.10/i686-w64-mingw32)
set(OPENAL_ROOT ${DEPS}/openal/openal-soft-1.25.2-bin)
set(ANGLE_ROOT ${DEPS}/angle)

file(GLOB_RECURSE PATCHES CONFIGURE_DEPENDS
     ${CMAKE_CURRENT_SOURCE_DIR}/patches/*.patch
     ${ROOT}/port/linux/patches/*.patch)

find_package(Python3 REQUIRED COMPONENTS Interpreter)
execute_process(COMMAND ${Python3_EXECUTABLE} -B ${CMAKE_CURRENT_SOURCE_DIR}/units.py ${ROOT} ${CMAKE_BINARY_DIR}
                OUTPUT_FILE ${CMAKE_BINARY_DIR}/units.cmake RESULT_VARIABLE UNITS_RESULT)
if(UNITS_RESULT)
  message(FATAL_ERROR "units.py failed")
endif()
set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS
             ${ROOT}/config/units.csv ${ROOT}/config/thirdparty.csv ${CMAKE_CURRENT_SOURCE_DIR}/units.py
             ${PATCHES})
include(${CMAKE_BINARY_DIR}/units.cmake)

add_executable(gtasa ${GAME_SOURCES} platform/OSWrapperWin.cpp platform/Input.cpp platform/Stubs.cpp)

target_include_directories(gtasa PRIVATE
  ${CMAKE_CURRENT_SOURCE_DIR}/include
  ${ANGLE_ROOT}/include
  ${SDL2_ROOT}/include/SDL2
  ${OPENAL_ROOT}/include
  ${ROOT}/src ${ROOT}/src/OSWrapper ${ROOT}/src/OSWrapper/OS_AND/BUILD/jnilibs
  ${ROOT}/thirdparty/nvidia-tegra ${ROOT}/thirdparty ${ROOT}/thirdparty/jpeg-6b
  ${ROOT}/thirdparty/zlib-1.1.3 ${ROOT}/thirdparty/libpng-1.6.34 ${ROOT}/thirdparty/mpg123-1.13.3/Mobile)

target_compile_options(gtasa PRIVATE
  -msse2 -mfpmath=sse -fno-strict-aliasing -fno-math-errno -w
  -include ${CMAKE_CURRENT_SOURCE_DIR}/include/gtasa_win_compat.h)

target_compile_definitions(gtasa PRIVATE
  GTASA_WINDOWS SDL_MAIN_HANDLED PNG_ARM_NEON_OPT=0 NOMINMAX WIN32_LEAN_AND_MEAN)

target_link_options(gtasa PRIVATE
  -Wl,--enable-stdcall-fixup
  -Wl,--defsym,_ZN6CStats21GetPercentageProgressEv=__ZN6CStats21GetPercentageProgressEv
  -Wl,--defsym,_ZN6CStats24GetTimesMissionAttemptedEh=__ZN6CStats24GetTimesMissionAttemptedEh
  -static-libgcc -static-libstdc++)

target_link_libraries(gtasa PRIVATE
  ${SDL2_ROOT}/lib/libSDL2.dll.a
  ${OPENAL_ROOT}/libs/Win32/libOpenAL32.dll.a
  ${ANGLE_ROOT}/lib/libGLESv2.dll.a
  ${ANGLE_ROOT}/lib/libEGL.dll.a
  -Wl,-Bstatic -lpthread -Wl,-Bdynamic
  ws2_32)

add_custom_command(TARGET gtasa POST_BUILD
  COMMAND ${CMAKE_COMMAND} -E copy_if_different
    "${SDL2_ROOT}/bin/SDL2.dll"
    "${ANGLE_ROOT}/bin/libEGL.dll"
    "${ANGLE_ROOT}/bin/libGLESv2.dll"
    "${ANGLE_ROOT}/bin/d3dcompiler_47.dll"
    "$<TARGET_FILE_DIR:gtasa>"
  COMMAND ${CMAKE_COMMAND} -E copy_if_different
    "${OPENAL_ROOT}/bin/Win32/soft_oal.dll"
    "$<TARGET_FILE_DIR:gtasa>/OpenAL32.dll")
