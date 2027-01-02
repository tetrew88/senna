"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceActivated
    target = InterfaceTarget()
    mothers = (InterfaceStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "interfaceStateEvent",
        "event": "interface activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface activated event",
        "classDescription": "class contained all basic information/functinality of an interface activated event"
    }
