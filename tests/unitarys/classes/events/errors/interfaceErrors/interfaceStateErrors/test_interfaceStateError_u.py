"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceStateError
    target = InterfaceTarget()
    mothers = (ClassStateError, InterfaceError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "interfaceStateError",
        "event": "interface state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface state error",
        "classDescription": "class contained all basic information/functinality of all interface state error of the core"
    }
