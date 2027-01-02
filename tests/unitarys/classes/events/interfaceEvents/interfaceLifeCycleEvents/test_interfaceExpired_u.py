"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceExpired
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleEvent,)
    defaultValues = {
        "eventType": "interfaceLifeCycleEvent",
        "event": "interface expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface expired event",
        "classDescription": "class contained all basic information/functinality of an interface expired event"
    }
