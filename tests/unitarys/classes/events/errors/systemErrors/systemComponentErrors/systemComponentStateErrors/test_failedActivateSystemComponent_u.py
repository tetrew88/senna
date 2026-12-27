"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedActivateSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemComponentStateError",
        "event": "failed activate system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate system component error",
        "classDescription": "class contained all basic information/functinality of a failed activate system component error"
    }
