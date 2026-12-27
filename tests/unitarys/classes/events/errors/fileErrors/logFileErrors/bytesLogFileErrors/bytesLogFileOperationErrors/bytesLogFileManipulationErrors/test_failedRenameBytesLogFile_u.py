"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedRenameBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedRenameBytesFile, FailedRenameLogFile, BytesLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "bytesLogFileManipulationError",
        "event": "failed rename bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed rename bytes log file error"
    }
