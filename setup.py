from setuptools import setup

__version__ = '1.0.0'

setup(name='pql',
      version=__version__,
      description='A python expression to MongoDB query translator',
      author='Alon Horev',
      author_email='alon@horev.net',
      url='https://github.com/alonho/pql',
      classifiers = ["Development Status :: 4 - Beta",
                     "Intended Audience :: Developers",
                     "Programming Language :: Python :: 3.8",
                     "Programming Language :: Python :: 3.9",
                     "Programming Language :: Python :: 3.10",
                     "Programming Language :: Python :: 3.11",
                     "Programming Language :: Python :: 3.12",
                     "Operating System :: POSIX :: Linux",
                     "Operating System :: MacOS :: MacOS X"],
      license='BSD',
      install_requires=['pymongo>=4.6,<5.0',      # Latest stable 4.x series
                        'python-dateutil>=2.8.2,<3.0',  # Latest stable 2.x series
                        'astor>=0.8.1,<1.0'],       # Add missing dependency
      packages=['pql'])
