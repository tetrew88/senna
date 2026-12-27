"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedReadConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadConfigFile
    target = ConfigFileTarget()
    mothers = (FailedReadFile, ConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "configFileAccessError",
        "event": "failed read config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read config file error",
        "classDescription": "class contained all basic information/functinality of a failed read config file error"
    }
