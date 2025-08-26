cmake_minimum_required(VERSION 3.8)
project(robovision_scan)

find_package(ament_cmake REQUIRED)
find_package(rclpy REQUIRED)
find_package(xacro REQUIRED)

# Install Python nodes (if you have scripts like circle_scanner.py later)
install(
  PROGRAMS
    scripts/circle_scanner.py
  DESTINATION lib/${PROJECT_NAME}
)

# Install launch files
install(DIRECTORY launch/
  DESTINATION share/${PROJECT_NAME}/launch
)

# Install worlds and urdf
install(DIRECTORY
  urdf
  worlds
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
