"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceModificationDenied
    target = InterfaceTarget()
    mothers = (InterfaceStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "interfaceStateEvent",
        "event": "interface modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of interface modification denied event",
        "classDescription": "class contained all basic information/functinality of an interface modification denied event"
    }
