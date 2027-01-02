"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedActivateInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateInterface
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "interfaceStateError",
        "event": "failed activate interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate interface error",
        "classDescription": "class contained all basic information/functinality of a failed activate interface error"
    }
