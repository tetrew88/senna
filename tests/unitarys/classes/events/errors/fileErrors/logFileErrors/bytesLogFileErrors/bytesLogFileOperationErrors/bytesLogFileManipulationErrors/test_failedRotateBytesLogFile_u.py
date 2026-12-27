"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedRotateBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRotateBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRotateBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRotateBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedRotateLogFile, BytesLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rotate",
        "eventType": "bytesLogFileManipulationError",
        "event": "failed rotate bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rotate bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed rotate bytes log file error"
    }
