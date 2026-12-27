"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.jsonFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileTagsError
    target = JsonFileTarget()
    mothers = (FileTagsError, JsonFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "jsonFileTagsError",
        "event": "json file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json file tags error",
        "classDescription": "class contained all basic information/functinality of all json file tags error of the core"
    }
