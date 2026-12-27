"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.configFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileManipulationError
    target = ConfigFileTarget()
    mothers = (FileManipulationError, ConfigFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "configFileManipulationError",
        "event": "config file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of config file manipulation error",
        "classDescription": "class contained all basic information/functinality of all config file manipulation error of the core"
    }
