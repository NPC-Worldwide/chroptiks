from setuptools import setup, find_packages

setup(
    name='chroptiks',
    version='0.2.0',
    packages=find_packages(),
    install_requires=[
        'matplotlib', 'numpy', 'scipy'  # Add your dependencies here
    ],
    extras_require={
        'agent': ['npcpy', 'mcp'],
        'test': ['pytest', 'pytest-cov'],
    },
    include_package_data=True,
    package_data={'chroptiks': ['matplotlibrc']},
    # Additional metadata
    author='Chris Agostino',
    author_email='cjp.agostino@gmail.com',
    long_description=open('README.rst').read(),  # or README.rst if using RST
    long_description_content_type='text/x-rst',  # This is important for rendering the README on PyPI

    description='A set of helper functions for quickly making matplotlib plots with a high number of built-in options.',
    license='MIT',
    keywords='matplotlib plotting utilities',
    url='https://github.com/cagostino/chroptiks', # Optional
)
