"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileTagsErrors.jsonConfigFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileTagsError
    target = JsonConfigFileTarget()
    mothers = (JsonFileTagsError, ConfigFileTagsError, JsonConfigFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "jsonConfigFileTagsError",
        "event": "json config file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json config file tags error",
        "classDescription": "class contained all basic information/functinality of all json config file tags error of the core"
    }
