"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedReadLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadLogFile
    target = LogFileTarget()
    mothers = (FailedReadFile, LogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "logFileAccessError",
        "event": "failed read log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read log file error",
        "classDescription": "class contained all basic information/functinality of a failed read log file error"
    }
