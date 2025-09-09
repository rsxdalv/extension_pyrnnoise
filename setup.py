import setuptools

setuptools.setup(
    name="extension_pyrnnoise",
    packages=setuptools.find_namespace_packages(),
    version="0.0.1",
    author="rsxdalv",
    description="A template extension for TTS Generation WebUI",
    url="https://github.com/rsxdalv/extension_pyrnnoise",
    project_urls={},
    scripts=[],
    install_requires=[
        "pyrnnoise",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
