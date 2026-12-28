"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.failedRemoveModTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveModTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveModTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveModTag
    target = ModTarget()
    mothers = (ModTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "modTagsError",
        "event": "failed remove mod tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove mod tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove mod tag error"
    }
