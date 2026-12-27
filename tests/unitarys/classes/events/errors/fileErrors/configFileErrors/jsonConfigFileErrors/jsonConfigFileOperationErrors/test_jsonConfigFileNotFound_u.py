"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileNotFound
    target = JsonConfigFileTarget()
    mothers = (JsonFileNotFound, ConfigFileNotFound, JsonConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonConfigFileOperationError",
        "event": "json config file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of json config file not found error",
        "classDescription": "class contained all basic information/functinality of a json config file not found error"
    }
