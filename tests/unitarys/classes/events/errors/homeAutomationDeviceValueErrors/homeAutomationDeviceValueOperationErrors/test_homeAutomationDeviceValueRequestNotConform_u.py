"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueRequestNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueRequestNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueRequestNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueRequestNotConform
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueOperationError,)
    defaultValues = {
        "homeAutomationDeviceValueAction": "request",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationError",
        "event": "home automation device value request not conform",
        "eventCode": CODE_NOT_CONFORM,
        "eventLevel": 2,
        "description": "instance of home automation device value request not conform error",
        "classDescription": "class contained all basic information/functinality of a home automation device value request not conform error"
    }
