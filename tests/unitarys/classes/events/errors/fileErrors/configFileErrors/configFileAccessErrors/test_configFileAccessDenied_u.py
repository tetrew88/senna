"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileAccessDenied
    target = ConfigFileTarget()
    mothers = (FileAccessDenied, ConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "configFileAccessError",
        "event": "config file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of config file access denied error",
        "classDescription": "class contained all basic information/functinality of a config file access denied error"
    }
