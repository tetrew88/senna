"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceInitialized
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleEvent,)
    defaultValues = {
        "eventType": "interfaceLifeCycleEvent",
        "event": "interface initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface initialized event",
        "classDescription": "class contained all basic information/functinality of an interface initialized event"
    }
