"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedMoveBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveBytesFile
    target = BytesFileTarget()
    mothers = (FailedMoveFile, BytesFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "bytesFileManipulationError",
        "event": "failed move bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed move bytes file error"
    }
