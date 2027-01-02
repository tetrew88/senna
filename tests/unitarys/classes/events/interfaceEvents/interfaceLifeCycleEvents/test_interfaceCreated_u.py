"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceCreated
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleEvent,)
    defaultValues = {
        "eventType": "interfaceLifeCycleEvent",
        "event": "interface created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface created event",
        "classDescription": "class contained all basic information/functinality of an interface created event"
    }
