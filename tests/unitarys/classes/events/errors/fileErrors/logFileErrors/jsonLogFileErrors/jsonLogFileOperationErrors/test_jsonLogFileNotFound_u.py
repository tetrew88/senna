"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileNotFound
    target = JsonLogFileTarget()
    mothers = (JsonFileNotFound, LogFileNotFound, JsonLogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonLogFileOperationError",
        "event": "json log file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of json log file not found error",
        "classDescription": "class contained all basic information/functinality of a json log file not found error"
    }
