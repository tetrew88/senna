"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileError
    target = JsonLogFileTarget()
    mothers = (JsonLogFileEvent, JsonFileError, LogFileError)
    defaultValues = {
        "eventType": "jsonLogFileError",
        "event": "json log file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file error",
        "classDescription": "class contained all basic information/functinality of all json log file error of the core"
    }
