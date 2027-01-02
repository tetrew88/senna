"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceRestarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceRestarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceRestarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceRestarted
    target = InterfaceTarget()
    mothers = (InterfaceOperationEvent,)
    defaultValues = {
        "interfaceAction": "restart",
        "eventType": "interfaceOperationEvent",
        "event": "interface restarted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface restarted event",
        "classDescription": "class contained all basic information/functinality of an interface restarted event"
    }
