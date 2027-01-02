"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedDisableInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableInterface
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "interfaceStateError",
        "event": "failed disable interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable interface error",
        "classDescription": "class contained all basic information/functinality of a failed disable interface error"
    }
