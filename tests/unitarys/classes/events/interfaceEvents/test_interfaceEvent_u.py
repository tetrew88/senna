"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceEvent
    target = InterfaceTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "interfaceEvent",
        "event": "interface event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface event",
        "classDescription": "class contained all basic information/functinality of all interface event of the core"
    }
