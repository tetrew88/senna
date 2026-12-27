"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedUpdateSystemTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemTags
    target = SystemTarget()
    mothers = (SystemTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "systemTagsError",
        "event": "failed update system tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system tags error",
        "classDescription": "class contained all basic information/functinality of a failed update system tags error"
    }
