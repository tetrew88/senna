"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.invalidLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidLogFile
    target = LogFileTarget()
    mothers = (LogFileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "logFileAccessError",
        "event": "invalid log file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid log file error",
        "classDescription": "class contained all basic information/functinality of a invalid log file error"
    }
