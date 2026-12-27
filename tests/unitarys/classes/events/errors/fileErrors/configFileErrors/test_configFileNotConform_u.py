"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileNotConform
    target = ConfigFileTarget()
    mothers = (FileNotConform, ConfigFileError)
    defaultValues = {
        "eventType": "configFileError",
        "event": "config file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of config file not conform error",
        "classDescription": "class contained all basic information/functinality of a config file not conform error"
    }
