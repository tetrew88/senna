"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceInactiveError
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "interfaceStateError",
        "event": "interface inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of interface inactive error",
        "classDescription": "class contained all basic information/functinality of an interface inactive error"
    }
