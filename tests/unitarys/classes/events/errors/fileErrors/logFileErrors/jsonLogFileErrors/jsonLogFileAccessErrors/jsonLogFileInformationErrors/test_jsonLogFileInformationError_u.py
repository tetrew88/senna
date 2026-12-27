"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.jsonLogFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileInformationError
    target = JsonLogFileTarget()
    mothers = (JsonFileInformationError, LogFileInformationError, JsonLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "json log file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json log file information error",
        "classDescription": "class contained all basic information/functinality of a json log file information error"
    }
