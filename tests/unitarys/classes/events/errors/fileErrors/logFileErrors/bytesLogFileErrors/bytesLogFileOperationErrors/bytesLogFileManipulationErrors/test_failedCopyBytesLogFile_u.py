"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedCopyBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedCopyBytesFile, FailedCopyLogFile, BytesLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "bytesLogFileManipulationError",
        "event": "failed copy bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed copy bytes log file error"
    }
