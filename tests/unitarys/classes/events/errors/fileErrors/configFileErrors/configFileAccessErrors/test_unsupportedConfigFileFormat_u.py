"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.unsupportedConfigFileFormat import *
from tests.commons.commonTargetEventTests_u import *

class Test_unsupportedConfigFileFormat_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UnsupportedConfigFileFormat

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UnsupportedConfigFileFormat
    target = ConfigFileTarget()
    mothers = (ConfigFileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileAccessError",
        "event": "unsupported config file format",
        "eventCode": 415,
        "eventLevel": 2,
        "description": "instance of unsupported config file format error",
        "classDescription": "class contained all basic information/functinality of a unsupported config file format error"
    }
