from setuptools import setup, find_packages

setup(
    name='delivery_backend',
    version='1.0.0',
    description='Flask backend for delivery database management',
    author='Student',
    packages=find_packages(),
    install_requires=[
        'Flask==3.0.0',
        'Flask-CORS==4.0.0',
        'mysql-connector-python==8.2.0',
        'PyYAML==6.0.1',
    ],
    python_requires='>=3.7',
)
