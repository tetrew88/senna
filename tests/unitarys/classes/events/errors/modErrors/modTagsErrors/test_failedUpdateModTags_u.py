"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.failedUpdateModTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModTags
    target = ModTarget()
    mothers = (ModTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "modTagsError",
        "event": "failed update mod tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod tags error",
        "classDescription": "class contained all basic information/functinality of a failed update mod tags error"
    }
