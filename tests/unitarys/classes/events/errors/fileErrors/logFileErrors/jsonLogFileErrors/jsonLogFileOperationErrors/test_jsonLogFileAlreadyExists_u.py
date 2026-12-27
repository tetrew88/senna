"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileAlreadyExists
    target = JsonLogFileTarget()
    mothers = (JsonFileAlreadyExists, LogFileAlreadyExists, JsonLogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonLogFileOperationError",
        "event": "json log file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json log file already exists error",
        "classDescription": "class contained all basic information/functinality of a json log file already exists error"
    }
