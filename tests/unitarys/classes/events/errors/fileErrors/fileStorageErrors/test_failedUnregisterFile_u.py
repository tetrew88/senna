"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedUnregisterFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterFile
    target = FileTarget()
    mothers = (FileStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "fileStorageError",
        "event": "failed unregister file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister file error"
    }
