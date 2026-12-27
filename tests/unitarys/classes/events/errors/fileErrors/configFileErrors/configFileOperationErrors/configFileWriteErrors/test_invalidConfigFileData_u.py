"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.invalidConfigFileData import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidConfigFileData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidConfigFileData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidConfigFileData
    target = ConfigFileTarget()
    mothers = (ConfigFileWriteError,)
    defaultValues = {
        "fileAction": "write",
        "eventType": "configFileWriteError",
        "event": "invalid config file data",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid config file data error",
        "classDescription": "class contained all basic information/functinality of a invalid config file data error"
    }
