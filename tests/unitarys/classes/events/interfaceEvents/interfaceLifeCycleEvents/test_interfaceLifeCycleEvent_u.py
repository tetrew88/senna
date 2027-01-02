"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceLifeCycleEvent
    target = InterfaceTarget()
    mothers = (ClassLifeCycleEvent, InterfaceEvent)
    defaultValues = {
        "eventType": "interfaceLifeCycleEvent",
        "event": "interface life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface life cycle event",
        "classDescription": "class contained all basic information/functinality of an interface life cycle event"
    }
