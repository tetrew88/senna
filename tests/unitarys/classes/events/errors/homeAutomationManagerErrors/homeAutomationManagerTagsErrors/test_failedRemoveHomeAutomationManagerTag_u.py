"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.failedRemoveHomeAutomationManagerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveHomeAutomationManagerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveHomeAutomationManagerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveHomeAutomationManagerTag
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "homeAutomationManagerTagsError",
        "event": "failed remove home automation manager tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove home automation manager tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove home automation manager tag error"
    }