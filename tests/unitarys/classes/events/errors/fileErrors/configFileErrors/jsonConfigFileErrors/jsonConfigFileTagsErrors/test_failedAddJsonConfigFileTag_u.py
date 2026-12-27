"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileTagsErrors.failedAddJsonConfigFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddJsonConfigFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddJsonConfigFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddJsonConfigFileTag
    target = JsonConfigFileTarget()
    mothers = (FailedAddJsonFileTag, FailedAddConfigFileTag, JsonConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "jsonConfigFileTagsError",
        "event": "failed add json config file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add json config file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add json config file tag error"
    }
