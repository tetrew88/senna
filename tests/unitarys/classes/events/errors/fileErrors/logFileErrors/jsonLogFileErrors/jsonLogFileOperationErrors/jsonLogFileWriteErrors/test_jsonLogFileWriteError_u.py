"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.jsonLogFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileWriteError
    target = JsonLogFileTarget()
    mothers = (JsonFileWriteError, LogFileWriteError, JsonLogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonLogFileWriteError",
        "event": "json log file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json log file write error",
        "classDescription": "class contained all basic information/functinality of all json log file write error of the core"
    }
