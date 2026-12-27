"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileAccessError
    target = JsonLogFileTarget()
    mothers = (JsonFileAccessError, LogFileAccessError, JsonLogFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonLogFileAccessError",
        "event": "json log file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of json log file access error",
        "classDescription": "class contained all basic information/functinality of all json log file access error of the core"
    }
