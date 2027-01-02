"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfacePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfacePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfacePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfacePriorityError
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "interfaceStateError",
        "event": "interface priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of interface priority error",
        "classDescription": "class contained all basic information/functinality of an interface priority error"
    }
