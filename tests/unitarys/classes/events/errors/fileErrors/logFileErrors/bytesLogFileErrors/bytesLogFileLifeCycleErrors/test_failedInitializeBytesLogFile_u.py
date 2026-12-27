"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedInitializeBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedInitializeBytesFile, FailedInitializeLogFile, BytesLogFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleError",
        "event": "failed initialize bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize bytes log file error"
    }
