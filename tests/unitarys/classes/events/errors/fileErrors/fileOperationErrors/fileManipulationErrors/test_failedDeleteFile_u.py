"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.failedDeleteFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteFile
    target = FileTarget()
    mothers = (FileManipulationError,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "fileManipulationError",
        "event": "failed delete file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete file error",
        "classDescription": "class contained all basic information/functinality of a failed delete file error"
    }
