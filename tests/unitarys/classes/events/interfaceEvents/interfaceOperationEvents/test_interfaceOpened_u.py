"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceOpened import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceOpened_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceOpened

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceOpened
    target = InterfaceTarget()
    mothers = (InterfaceOperationEvent,)
    defaultValues = {
        "interfaceAction": "open",
        "eventType": "interfaceOperationEvent",
        "event": "interface opened",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface opened event",
        "classDescription": "class contained all basic information/functinality of an interface opened event"
    }
