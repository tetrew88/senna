"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.bytesConfigFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileStorageError
    target = BytesConfigFileTarget()
    mothers = (BytesFileStorageError, ConfigFileStorageError, BytesConfigFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "bytesConfigFileStorageError",
        "event": "bytes config file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes config file storage error",
        "classDescription": "class contained all basic information/functinality of all bytes config file storage error of the core"
    }
