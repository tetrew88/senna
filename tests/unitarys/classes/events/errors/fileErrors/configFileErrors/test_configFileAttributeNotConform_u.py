"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileAttributeNotConform
    target = ConfigFileTarget()
    mothers = (FileAttributeNotConform, ConfigFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "configFileError",
        "event": "config file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of config file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a config file attribute not conform error"
    }
