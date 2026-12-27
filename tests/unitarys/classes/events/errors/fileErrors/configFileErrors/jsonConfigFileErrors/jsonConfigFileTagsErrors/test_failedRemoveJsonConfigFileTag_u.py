"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileTagsErrors.failedRemoveJsonConfigFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveJsonConfigFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveJsonConfigFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveJsonConfigFileTag
    target = JsonConfigFileTarget()
    mothers = (FailedRemoveJsonFileTag, FailedRemoveConfigFileTag, JsonConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "jsonConfigFileTagsError",
        "event": "failed remove json config file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove json config file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove json config file tag error"
    }
