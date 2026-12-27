"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedRemoveClassTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveClassTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveClassTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveClassTag
    target = MainClassTarget()
    mothers = (ClassTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "classTagsError",
        "event": "failed remove class tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove class tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove class tag error"
    }
