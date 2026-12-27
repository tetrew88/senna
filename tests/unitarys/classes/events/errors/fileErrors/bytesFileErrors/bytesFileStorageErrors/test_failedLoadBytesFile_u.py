"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedLoadBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadBytesFile
    target = BytesFileTarget()
    mothers = (FailedLoadFile, BytesFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "bytesFileStorageError",
        "event": "failed load bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed load bytes file error"
    }
