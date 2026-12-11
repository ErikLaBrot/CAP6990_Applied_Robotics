import os
from glob import glob
from setuptools import find_packages, setup
package_name = 'assignment_1'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][yma]*'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='erik',
    maintainer_email='ecb25@students.uwf.edu',
    description='Package for CAP6990 Assignment_1',
    license='NULL',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'random_publisher = assignment_1.random_publisher:main',
            'averaging_node = assignment_1.averaging_node:main'
        ],
    },
)
