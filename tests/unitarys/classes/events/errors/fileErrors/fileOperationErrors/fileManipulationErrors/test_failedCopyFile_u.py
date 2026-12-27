"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.failedCopyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyFile
    target = FileTarget()
    mothers = (FileManipulationError,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "fileManipulationError",
        "event": "failed copy file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy file error",
        "classDescription": "class contained all basic information/functinality of a failed copy file error"
    }
