"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceDisabled
    target = InterfaceTarget()
    mothers = (InterfaceStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "interfaceStateEvent",
        "event": "interface disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface disabled event",
        "classDescription": "class contained all basic information/functinality of an interface disabled event"
    }
