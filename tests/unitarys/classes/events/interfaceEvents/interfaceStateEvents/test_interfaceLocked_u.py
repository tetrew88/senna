"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceLocked
    target = InterfaceTarget()
    mothers = (InterfaceStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "interfaceStateEvent",
        "event": "interface locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface locked event",
        "classDescription": "class contained all basic information/functinality of an interface locked event"
    }
