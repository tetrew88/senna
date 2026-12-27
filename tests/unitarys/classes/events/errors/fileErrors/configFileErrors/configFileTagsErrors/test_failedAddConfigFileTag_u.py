"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedAddConfigFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddConfigFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddConfigFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddConfigFileTag
    target = ConfigFileTarget()
    mothers = (FailedAddFileTag, ConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "configFileTagsError",
        "event": "failed add config file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add config file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add config file tag error"
    }
