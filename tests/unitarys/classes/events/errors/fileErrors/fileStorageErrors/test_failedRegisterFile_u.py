"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedRegisterFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterFile
    target = FileTarget()
    mothers = (FileStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "fileStorageError",
        "event": "failed register file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register file error",
        "classDescription": "class contained all basic information/functinality of a failed register file error"
    }
