"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceStateChanged
    target = InterfaceTarget()
    mothers = (InterfaceStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "interfaceStateEvent",
        "event": "interface state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface state changed event",
        "classDescription": "class contained all basic information/functinality of an interface state changed event"
    }
