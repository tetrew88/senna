"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceUnlockedError
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "interfaceStateError",
        "event": "interface unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of interface unlocked error",
        "classDescription": "class contained all basic information/functinality of an interface unlocked error"
    }
