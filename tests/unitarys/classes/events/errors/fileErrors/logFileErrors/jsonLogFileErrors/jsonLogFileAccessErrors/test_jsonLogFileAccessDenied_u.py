"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileAccessDenied
    target = JsonLogFileTarget()
    mothers = (JsonFileAccessDenied, LogFileAccessDenied, JsonLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonLogFileAccessError",
        "event": "json log file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of json log file access denied error",
        "classDescription": "class contained all basic information/functinality of a json log file access denied error"
    }
