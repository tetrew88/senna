"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedUpdateSystemComponentTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemComponentTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemComponentTags
    target = SystemComponentTarget()
    mothers = (SystemComponentTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "systemComponentTagsError",
        "event": "failed update system component tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system component tags error",
        "classDescription": "class contained all basic information/functinality of a failed update system component tags error"
    }
