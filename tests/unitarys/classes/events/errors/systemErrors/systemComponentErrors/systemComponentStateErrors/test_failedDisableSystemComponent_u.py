"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedDisableSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemComponentStateError",
        "event": "failed disable system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable system component error",
        "classDescription": "class contained all basic information/functinality of a failed disable system component error"
    }
