from setuptools import find_packages, setup

package_name = 'super_roman_study_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/robot_system.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='namor',
    maintainer_email='romanmuharamov0@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
             'first_node = super_roman_study_pkg.first_node:main',
              'time_printer = super_roman_study_pkg.time_printer:main',
               'talker = super_roman_study_pkg.talker:main',
                'listener = super_roman_study_pkg.listener:main',
                 'even_number_publisher = super_roman_study_pkg.even_number_publisher:main',
                  'overflow_listener = super_roman_study_pkg.overflow_listener:main',
        ],
    },
)
