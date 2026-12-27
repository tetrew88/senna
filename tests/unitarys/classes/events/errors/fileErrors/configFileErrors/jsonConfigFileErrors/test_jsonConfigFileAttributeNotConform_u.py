"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileAttributeNotConform
    target = JsonConfigFileTarget()
    mothers = (JsonFileAttributeNotConform, ConfigFileAttributeNotConform, JsonConfigFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "jsonConfigFileError",
        "event": "json config file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of json config file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a json config file attribute not conform error"
    }
