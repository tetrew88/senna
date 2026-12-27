"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedCopyBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyBytesFile
    target = BytesFileTarget()
    mothers = (FailedCopyFile, BytesFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "bytesFileManipulationError",
        "event": "failed copy bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed copy bytes file error"
    }
