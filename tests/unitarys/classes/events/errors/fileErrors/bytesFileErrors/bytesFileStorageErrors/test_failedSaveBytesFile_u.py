"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedSaveBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveBytesFile
    target = BytesFileTarget()
    mothers = (FailedSaveFile, BytesFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "bytesFileStorageError",
        "event": "failed save bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed save bytes file error"
    }
