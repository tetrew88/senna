"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.failedUpdateHomeAutomationManagerTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationManagerTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationManagerTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationManagerTags
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "homeAutomationManagerTagsError",
        "event": "failed update home automation manager tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation manager tags error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation manager tags error"
    }