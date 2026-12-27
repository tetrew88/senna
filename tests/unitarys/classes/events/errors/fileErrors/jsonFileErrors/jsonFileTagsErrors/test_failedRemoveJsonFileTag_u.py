"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.failedRemoveJsonFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveJsonFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveJsonFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveJsonFileTag
    target = JsonFileTarget()
    mothers = (FailedRemoveFileTag, JsonFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "jsonFileTagsError",
        "event": "failed remove json file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove json file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove json file tag error"
    }
