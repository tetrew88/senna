"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceStateEvent
    target = InterfaceTarget()
    mothers = (ClassStateEvent, InterfaceEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "interfaceStateEvent",
        "event": "interface state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface state event",
        "classDescription": "class contained all basic information/functinality of an interface state event"
    }
