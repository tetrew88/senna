"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.failedInspectHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "homeAutomationManagerAccessError",
        "event": "failed inspect home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed inspect home automation manager error"
    }