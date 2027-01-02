"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceUpdated
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleEvent,)
    defaultValues = {
        "eventType": "interfaceLifeCycleEvent",
        "event": "interface updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface updated event",
        "classDescription": "class contained all basic information/functinality of an interface updated event"
    }
