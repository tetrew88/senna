"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedUnregisterBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterBytesFile
    target = BytesFileTarget()
    mothers = (FailedUnregisterFile, BytesFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "bytesFileStorageError",
        "event": "failed unregister bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister bytes file error"
    }
