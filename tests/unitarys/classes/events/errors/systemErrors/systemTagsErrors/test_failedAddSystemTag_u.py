"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedAddSystemTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddSystemTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddSystemTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddSystemTag
    target = SystemTarget()
    mothers = (SystemTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "systemTagsError",
        "event": "failed add system tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add system tag error",
        "classDescription": "class contained all basic information/functinality of a failed add system tag error"
    }
