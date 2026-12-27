"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileNotConform
    target = JsonLogFileTarget()
    mothers = (JsonFileNotConform, LogFileNotConform, JsonLogFileError)
    defaultValues = {
        "eventType": "jsonLogFileError",
        "event": "json log file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of json log file not conform error",
        "classDescription": "class contained all basic information/functinality of a json log file not conform error"
    }
