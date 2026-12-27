"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedRemoveConfigFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveConfigFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveConfigFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveConfigFileTag
    target = ConfigFileTarget()
    mothers = (FailedRemoveFileTag, ConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "configFileTagsError",
        "event": "failed remove config file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove config file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove config file tag error"
    }
