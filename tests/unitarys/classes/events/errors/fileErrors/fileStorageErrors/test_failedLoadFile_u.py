"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedLoadFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadFile
    target = FileTarget()
    mothers = (FileStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "fileStorageError",
        "event": "failed load file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load file error",
        "classDescription": "class contained all basic information/functinality of a failed load file error"
    }
