from setuptools import find_packages, setup

package_name = 'assignment_2'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='erik',
    maintainer_email='ecb25@gmail.com',
    description='CAP6990 Assignment 2',
    license='N/A',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'action_server = assignment_2.action_server:main',
            'client_node = assignment_2.client_node:main', 
        ],
    },
)
