"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileOperationError
    target = JsonConfigFileTarget()
    mothers = (JsonFileOperationError, ConfigFileOperationError, JsonConfigFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonConfigFileOperationError",
        "event": "json config file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file operation error",
        "classDescription": "class contained all basic information/functinality of all json config file operation error of the core"
    }
