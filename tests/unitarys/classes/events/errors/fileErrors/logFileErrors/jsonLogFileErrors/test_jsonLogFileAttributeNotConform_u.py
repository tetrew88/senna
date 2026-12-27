"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileAttributeNotConform
    target = JsonLogFileTarget()
    mothers = (JsonFileAttributeNotConform, LogFileAttributeNotConform, JsonLogFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "jsonLogFileError",
        "event": "json log file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of json log file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a json log file attribute not conform error"
    }
