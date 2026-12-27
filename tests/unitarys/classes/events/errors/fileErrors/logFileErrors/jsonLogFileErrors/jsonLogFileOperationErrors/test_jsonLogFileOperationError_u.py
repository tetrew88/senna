"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileOperationError
    target = JsonLogFileTarget()
    mothers = (JsonFileOperationError, LogFileOperationError, JsonLogFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonLogFileOperationError",
        "event": "json log file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file operation error",
        "classDescription": "class contained all basic information/functinality of all json log file operation error of the core"
    }
