"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedCreateBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedCreateBytesFile, FailedCreateLogFile, BytesLogFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleError",
        "event": "failed create bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed create bytes log file error"
    }
