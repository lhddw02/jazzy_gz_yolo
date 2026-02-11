cmake_minimum_required(VERSION 3.8)
project(yolobot_gazebo)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(moveit_ros_planning_interface REQUIRED)
find_package(rclpy REQUIRED)
find_package(ros2_control REQUIRED)
find_package(ros2_controllers REQUIRED)
find_package(controller_manager REQUIRED)
find_package(trajectory_msgs REQUIRED)
find_package(xacro REQUIRED)

add_executable(start_world_launch src/start_world_launch.cpp)

target_include_directories(start_world_launch PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include/${PROJECT_NAME}>)
target_compile_features(start_world_launch PUBLIC c_std_99 cxx_std_17)  # Require C99 and C++17
ament_target_dependencies(
  start_world_launch
  "moveit_ros_planning_interface"
  "rclpy"
  "ros2_control"
  "ros2_controllers"
  "controller_manager"
  "trajectory_msgs"
  "xacro"
)

install(TARGETS start_world_launch
  DESTINATION lib/${PROJECT_NAME})

# Copy necessary files to designated locations in the project
install (
  DIRECTORY 
    config 
    include 
    scripts 
    launch 
    worlds
  DESTINATION share/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

install(
  PROGRAMS
  scripts/subscriberImage.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
