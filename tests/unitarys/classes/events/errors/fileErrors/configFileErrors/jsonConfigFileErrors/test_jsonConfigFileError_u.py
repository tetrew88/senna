"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileError
    target = JsonConfigFileTarget()
    mothers = (JsonConfigFileEvent, JsonFileError, ConfigFileError)
    defaultValues = {
        "eventType": "jsonConfigFileError",
        "event": "json config file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file error",
        "classDescription": "class contained all basic information/functinality of all json config file error of the core"
    }
