"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileNotConform
    target = JsonFileTarget()
    mothers = (FileNotConform, JsonFileError)
    defaultValues = {
        "eventType": "jsonFileError",
        "event": "json file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of json file not conform error",
        "classDescription": "class contained all basic information/functinality of a json file not conform error"
    }
