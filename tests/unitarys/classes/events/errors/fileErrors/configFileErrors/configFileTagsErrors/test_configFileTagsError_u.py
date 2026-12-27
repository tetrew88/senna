"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.configFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileTagsError
    target = ConfigFileTarget()
    mothers = (FileTagsError, ConfigFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "configFileTagsError",
        "event": "config file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of config file tags error",
        "classDescription": "class contained all basic information/functinality of all config file tags error of the core"
    }
