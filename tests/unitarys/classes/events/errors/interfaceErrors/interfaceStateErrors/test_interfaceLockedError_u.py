"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceLockedError
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "interfaceStateError",
        "event": "interface locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of interface locked error",
        "classDescription": "class contained all basic information/functinality of an interface locked error"
    }
