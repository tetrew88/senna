"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.homeAutomationManagerTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerTagsError
    target = HomeAutomationManagerTarget()
    mothers = (ClassTagsError, HomeAutomationManagerError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "homeAutomationManagerTagsError",
        "event": "home automation manager tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation manager tags error",
        "classDescription": "class contained all basic information/functinality of all home automation manager tags error of the core"
    }