from setuptools import setup, find_packages

setup(
    name="sahtycare-tests",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        'pytest==7.4.3',
        'requests==2.31.0',
        'selenium==4.15.2',
        'webdriver-manager==4.0.1',
        'pandas==2.1.3',
        'openpyxl==3.1.2',
        'Faker==20.1.0',
        'python-dotenv==1.0.0',
    ],
)