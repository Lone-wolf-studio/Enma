"""Check for cloud SDK packages in the active Python environment."""

from importlib.metadata import PackageNotFoundError, distribution


def is_sdk_installed(package_name: str) -> bool:
    """Return whether a Python SDK distribution is installed.

    Pass the package name used with pip, such as boto3, azure-storage-blob,
    or google-cloud-storage.
    """
    try:
        distribution(package_name)
    except PackageNotFoundError:
        return False
    return True
