"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedUpdateBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedUpdateBytesFile, FailedUpdateLogFile, BytesLogFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleError",
        "event": "failed update bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes log file error"
    }
