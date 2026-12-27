"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.failedReadJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedReadJsonFile, FailedReadLogFile, JsonLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonLogFileAccessError",
        "event": "failed read json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read json log file error",
        "classDescription": "class contained all basic information/functinality of a failed read json log file error"
    }
