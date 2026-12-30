"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.failedAddHomeAutomationManagerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddHomeAutomationManagerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddHomeAutomationManagerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddHomeAutomationManagerTag
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "homeAutomationManagerTagsError",
        "event": "failed add home automation manager tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add home automation manager tag error",
        "classDescription": "class contained all basic information/functinality of a failed add home automation manager tag error"
    }