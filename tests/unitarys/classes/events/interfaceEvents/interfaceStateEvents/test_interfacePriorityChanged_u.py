"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfacePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfacePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfacePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfacePriorityChanged
    target = InterfaceTarget()
    mothers = (InterfaceStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "interfaceStateEvent",
        "event": "interface priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface priority changed event",
        "classDescription": "class contained all basic information/functinality of an interface priority changed event"
    }
