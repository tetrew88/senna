"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedDeleteBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteBytesFile
    target = BytesFileTarget()
    mothers = (FailedDeleteFile, BytesFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "bytesFileManipulationError",
        "event": "failed delete bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed delete bytes file error"
    }
