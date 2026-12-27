"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileNotConform
    target = JsonConfigFileTarget()
    mothers = (JsonFileNotConform, ConfigFileNotConform, JsonConfigFileError)
    defaultValues = {
        "eventType": "jsonConfigFileError",
        "event": "json config file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of json config file not conform error",
        "classDescription": "class contained all basic information/functinality of a json config file not conform error"
    }
