"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.jsonLogFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileTagsError
    target = JsonLogFileTarget()
    mothers = (JsonFileTagsError, LogFileTagsError, JsonLogFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "jsonLogFileTagsError",
        "event": "json log file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json log file tags error",
        "classDescription": "class contained all basic information/functinality of all json log file tags error of the core"
    }
