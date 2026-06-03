# CMakeLists.txt
cmake_minimum_required(VERSION 3.16)
project(gz_sonar_plugin)

set(CMAKE_CXX_STANDARD 17)
find_package(ament_cmake REQUIRED)
find_package(gz-sim8 REQUIRED)
find_package(gz-transport13 REQUIRED)
find_package(gz-msgs10 REQUIRED)

add_library(gz_sonar_plugin SHARED
  src/SonarPlugin.cpp
  src/AcousticRayTracer.cpp
  src/SoundSpeedProfile.cpp
  src/AttenuationModel.cpp
)

target_include_directories(gz_sonar_plugin PUBLIC include)

target_link_libraries(gz_sonar_plugin
  gz-sim8::gz-sim8
  gz-transport13::gz-transport13
  gz-msgs10::gz-msgs10
)

install(TARGETS gz_sonar_plugin
  DESTINATION lib/${PROJECT_NAME})
install(DIRECTORY worlds config launch
  DESTINATION share/${PROJECT_NAME})

ament_package()