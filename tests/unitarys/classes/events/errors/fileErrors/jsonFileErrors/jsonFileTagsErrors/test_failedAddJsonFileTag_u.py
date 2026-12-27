"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.failedAddJsonFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddJsonFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddJsonFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddJsonFileTag
    target = JsonFileTarget()
    mothers = (FailedAddFileTag, JsonFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "jsonFileTagsError",
        "event": "failed add json file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add json file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add json file tag error"
    }
