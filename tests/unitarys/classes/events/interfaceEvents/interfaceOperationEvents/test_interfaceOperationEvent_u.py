"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceOperationEvent
    target = InterfaceTarget()
    mothers = (InterfaceEvent,)
    defaultValues = {
        "interfaceAction": "",
        "eventType": "interfaceOperationEvent",
        "event": "interface operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface operation event",
        "classDescription": "class contained all basic information/functinality of all interface operation event of the core"
    }
