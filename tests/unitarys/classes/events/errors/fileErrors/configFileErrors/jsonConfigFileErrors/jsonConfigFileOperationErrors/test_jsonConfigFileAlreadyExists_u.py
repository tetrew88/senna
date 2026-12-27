"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileAlreadyExists
    target = JsonConfigFileTarget()
    mothers = (JsonFileAlreadyExists, ConfigFileAlreadyExists, JsonConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonConfigFileOperationError",
        "event": "json config file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json config file already exists error",
        "classDescription": "class contained all basic information/functinality of a json config file already exists error"
    }
