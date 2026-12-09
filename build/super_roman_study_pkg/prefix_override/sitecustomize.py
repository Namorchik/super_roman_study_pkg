import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/namor/ros2_ws/src/super_roman_study_pkg/install/super_roman_study_pkg'
