"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.configFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileInformationError
    target = ConfigFileTarget()
    mothers = (FileInformationError, ConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "config file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of config file information error",
        "classDescription": "class contained all basic information/functinality of a config file information error"
    }
