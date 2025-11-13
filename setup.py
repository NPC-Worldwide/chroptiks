from setuptools import setup, find_packages

setup(
    name='chroptiks',
    version='0.2.0',
    packages=find_packages(),
    install_requires=[
        'matplotlib', 'numpy', 'scipy'  # Add your dependencies here
    ],
    # Additional metadata
    author='Chris Agostino',
    author_email='cjp.agostino@gmail.com',
    long_description=open('README.rst').read(),  # or README.rst if using RST
    long_description_content_type='text/x-rst',  # This is important for rendering the README on PyPI

    description='A comprehensive Python plotting toolkit that simplifies the creation of beautiful, publication-ready visualizations with 13 different plot types.',
    license='MIT',
    keywords='matplotlib plotting utilities visualization charts graphs data-visualization',
    url='https://github.com/cagostino/chroptiks', # Optional
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Intended Audience :: Science/Research',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Topic :: Scientific/Engineering :: Visualization',
    ],
    python_requires='>=3.6',
)
