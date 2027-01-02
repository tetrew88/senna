"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceActiveError
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "interfaceStateError",
        "event": "interface active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of interface active error",
        "classDescription": "class contained all basic information/functinality of an interface active error"
    }
