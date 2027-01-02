"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceCrashed import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceCrashed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceCrashed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceCrashed
    target = InterfaceTarget()
    mothers = (InterfaceOperationEvent,)
    defaultValues = {
        "exitCode": 0,
        "interfaceAction": "",
        "eventType": "interfaceOperationEvent",
        "event": "interface crashed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface crashed event",
        "classDescription": "class contained all basic information/functinality of an interface crashed event"
    }
