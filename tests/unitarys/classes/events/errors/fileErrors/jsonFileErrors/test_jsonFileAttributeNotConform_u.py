"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileAttributeNotConform
    target = JsonFileTarget()
    mothers = (FileAttributeNotConform, JsonFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "jsonFileError",
        "event": "json file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of json file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a json file attribute not conform error"
    }
