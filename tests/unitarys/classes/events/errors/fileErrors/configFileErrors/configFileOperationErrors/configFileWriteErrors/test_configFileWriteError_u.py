"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.configFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileWriteError
    target = ConfigFileTarget()
    mothers = (FileWriteError, ConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "configFileWriteError",
        "event": "config file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of config file write error",
        "classDescription": "class contained all basic information/functinality of all config file write error of the core"
    }
