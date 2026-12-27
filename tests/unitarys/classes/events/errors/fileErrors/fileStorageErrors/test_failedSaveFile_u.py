"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedSaveFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveFile
    target = FileTarget()
    mothers = (FileStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "fileStorageError",
        "event": "failed save file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save file error",
        "classDescription": "class contained all basic information/functinality of a failed save file error"
    }
