"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.jsonConfigFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileManipulationError
    target = JsonConfigFileTarget()
    mothers = (JsonFileManipulationError, ConfigFileManipulationError, JsonConfigFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "jsonConfigFileManipulationError",
        "event": "json config file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json config file manipulation error",
        "classDescription": "class contained all basic information/functinality of all json config file manipulation error of the core"
    }
