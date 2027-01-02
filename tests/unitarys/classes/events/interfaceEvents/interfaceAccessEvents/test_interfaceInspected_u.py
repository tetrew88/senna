"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceAccessEvents.interfaceInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceInspected
    target = InterfaceTarget()
    mothers = (InterfaceAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "interfaceAccessEvent",
        "event": "interface inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface inspected event",
        "classDescription": "class contained all basic information/functinality of an interface inspected event"
    }
