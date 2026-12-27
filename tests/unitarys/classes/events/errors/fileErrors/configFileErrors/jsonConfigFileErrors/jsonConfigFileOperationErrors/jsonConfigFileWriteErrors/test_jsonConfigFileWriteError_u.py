"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.jsonConfigFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileWriteError
    target = JsonConfigFileTarget()
    mothers = (JsonFileWriteError, ConfigFileWriteError, JsonConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonConfigFileWriteError",
        "event": "json config file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json config file write error",
        "classDescription": "class contained all basic information/functinality of all json config file write error of the core"
    }
