"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedDeleteBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedDeleteBytesFile, FailedDeleteLogFile, BytesLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "bytesLogFileManipulationError",
        "event": "failed delete bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed delete bytes log file error"
    }
