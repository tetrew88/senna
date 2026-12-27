"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedRenameBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameBytesFile
    target = BytesFileTarget()
    mothers = (FailedRenameFile, BytesFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "bytesFileManipulationError",
        "event": "failed rename bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed rename bytes file error"
    }
