"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerReadOnlyError
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationManagerStateError",
        "event": "home automation manager read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation manager read only error",
        "classDescription": "class contained all basic information/functinality of a home automation manager read only error"
    }