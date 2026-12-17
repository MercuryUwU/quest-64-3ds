# Quest 64: Recompiled for the Nintendo 3DS (rt64-3ds).
cmake_minimum_required(VERSION 3.20)
project(Quest64Recompiled3DS LANGUAGES C CXX ASM)

set(Q64_ROOT "${CMAKE_CURRENT_LIST_DIR}/../..")
set(RT64_3DS_DIR "${Q64_ROOT}/lib/rt64-3ds" CACHE PATH "rt64-3ds checkout")
set(RT64_3DS_NMR_DIR "${Q64_ROOT}/lib/N64ModernRuntime")
option(Q64_GPR32 "32-bit N64 registers" ON)
if(Q64_GPR32)
    add_compile_definitions(RECOMP_GPR32=1)
endif()
add_subdirectory("${RT64_3DS_DIR}" "${CMAKE_CURRENT_BINARY_DIR}/rt64-3ds")
if(Q64_GPR32)
    rt64_3ds_check_gpr32("${Q64_ROOT}/RecompiledFuncs" "${Q64_ROOT}/RecompiledPatches")
endif()

file(GLOB FUNC_SOURCES CONFIGURE_DEPENDS "${Q64_ROOT}/RecompiledFuncs/*.c")
add_library(RecompiledFuncs STATIC ${FUNC_SOURCES} "${Q64_ROOT}/RecompiledFuncs/lookup.cpp")
target_include_directories(RecompiledFuncs PRIVATE
    "${Q64_ROOT}/RecompiledFuncs" "${CMAKE_CURRENT_LIST_DIR}"
    "${RT64_3DS_NMR_DIR}/N64Recomp/include" "${RT64_3DS_NMR_DIR}/ultramodern/include" "${RT64_3DS_NMR_DIR}/librecomp/include"
    "${Q64_ROOT}/include")
target_compile_options(RecompiledFuncs PRIVATE
    -O2 -fno-strict-aliasing -w -Wno-implicit-function-declaration -Wno-error=implicit-function-declaration
    -include "${CMAKE_CURRENT_LIST_DIR}/quest64_host_protos.h")

add_library(RecompiledPatches STATIC
    "${Q64_ROOT}/RecompiledPatches/patches.c"
    "${Q64_ROOT}/RecompiledPatches/patches_bin.c")
target_include_directories(RecompiledPatches PRIVATE
    "${Q64_ROOT}/RecompiledPatches" "${CMAKE_CURRENT_LIST_DIR}"
    "${RT64_3DS_NMR_DIR}/N64Recomp/include" "${RT64_3DS_NMR_DIR}/ultramodern/include" "${RT64_3DS_NMR_DIR}/librecomp/include")
target_compile_options(RecompiledPatches PRIVATE
    -O2 -fno-strict-aliasing -w -Wno-implicit-function-declaration -Wno-error=implicit-function-declaration)

add_executable(Quest64Recompiled3DS
    main_3ds.cpp
    recomp_api_3ds.cpp
    controller_pak.cpp
    french_vanilla.cpp
    "${Q64_ROOT}/rsp/aspMain.cpp"
    "${Q64_ROOT}/src/main/register_overlays.cpp"
    "${Q64_ROOT}/src/main/register_patches.cpp")
target_include_directories(Quest64Recompiled3DS PRIVATE
    "${CMAKE_CURRENT_LIST_DIR}" "${Q64_ROOT}/include" "${Q64_ROOT}"
    "${Q64_ROOT}/RecompiledFuncs" "${Q64_ROOT}/RecompiledPatches"
    "${RT64_3DS_NMR_DIR}/N64Recomp/include" "${RT64_3DS_NMR_DIR}/thirdparty")
target_compile_options(Quest64Recompiled3DS PRIVATE -O2 -Wno-unused-parameter)
set_source_files_properties("${Q64_ROOT}/rsp/aspMain.cpp" PROPERTIES COMPILE_OPTIONS "-O3;-fno-strict-aliasing")
target_link_libraries(Quest64Recompiled3DS PRIVATE
    recomp_3ds rt64_3ds RecompiledPatches RecompiledFuncs ultramodern librecomp citro3d ctru m)
target_link_options(Quest64Recompiled3DS PRIVATE "-Wl,-Map,${CMAKE_CURRENT_BINARY_DIR}/Quest64Recompiled3DS.map")
rt64_3ds_check_patch_ram(Quest64Recompiled3DS "${Q64_ROOT}/patches/patches.map")

set(Q64_TITLE "Quest 64")
set(Q64_DESCRIPTION "Quest 64 for 3DS - native port")
add_3dsx(Quest64Recompiled3DS TITLE "${Q64_TITLE}" DESCRIPTION "${Q64_DESCRIPTION}"
         ICON "${CMAKE_CURRENT_LIST_DIR}/icon.png")
include("${RT64_3DS_DIR}/cmake/Cia.cmake")
add_cia(Quest64Recompiled3DS RSF "${RT64_3DS_DIR}/cia/template.rsf" TITLE "${Q64_TITLE}" PRODUCT "QUEST64-3DS" UNIQUEID 0xF5164
        ICON "${CMAKE_CURRENT_LIST_DIR}/icon.png" DESCRIPTION "${Q64_DESCRIPTION}"
        BANNER_CGFX "${CMAKE_CURRENT_LIST_DIR}/banner.cgfx" BANNER_WAV "${CMAKE_CURRENT_LIST_DIR}/banner.wav"
        OLD3DS_MODE 80MB)
