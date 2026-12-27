"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedRegisterBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterBytesFile
    target = BytesFileTarget()
    mothers = (FailedRegisterFile, BytesFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "bytesFileStorageError",
        "event": "failed register bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed register bytes file error"
    }
