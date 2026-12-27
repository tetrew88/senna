"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.invalidJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidJsonLogFile
    target = JsonLogFileTarget()
    mothers = (InvalidJsonFile, InvalidLogFile, JsonLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonLogFileAccessError",
        "event": "invalid json log file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid json log file error",
        "classDescription": "class contained all basic information/functinality of a invalid json log file error"
    }
