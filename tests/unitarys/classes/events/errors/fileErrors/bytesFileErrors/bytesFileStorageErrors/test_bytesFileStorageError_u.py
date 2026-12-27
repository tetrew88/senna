"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.bytesFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileStorageError
    target = BytesFileTarget()
    mothers = (FileStorageError, BytesFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "bytesFileStorageError",
        "event": "bytes file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes file storage error",
        "classDescription": "class contained all basic information/functinality of all bytes file storage error of the core"
    }
