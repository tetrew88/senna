"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceClosed import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceClosed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceClosed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceClosed
    target = InterfaceTarget()
    mothers = (InterfaceOperationEvent,)
    defaultValues = {
        "interfaceAction": "close",
        "eventType": "interfaceOperationEvent",
        "event": "interface closed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface closed event",
        "classDescription": "class contained all basic information/functinality of an interface closed event"
    }
