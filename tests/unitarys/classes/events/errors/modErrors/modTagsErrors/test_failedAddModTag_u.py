"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.failedAddModTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddModTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddModTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddModTag
    target = ModTarget()
    mothers = (ModTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "modTagsError",
        "event": "failed add mod tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add mod tag error",
        "classDescription": "class contained all basic information/functinality of a failed add mod tag error"
    }
