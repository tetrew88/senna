"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileAccessError
    target = ConfigFileTarget()
    mothers = (FileAccessError, ConfigFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "configFileAccessError",
        "event": "config file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of config file access error",
        "classDescription": "class contained all basic information/functinality of all config file access error of the core"
    }
