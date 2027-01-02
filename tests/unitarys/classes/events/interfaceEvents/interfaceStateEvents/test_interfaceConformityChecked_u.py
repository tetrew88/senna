"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceConformityChecked
    target = InterfaceTarget()
    mothers = (InterfaceStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "interfaceStateEvent",
        "event": "interface conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface conformity checked event",
        "classDescription": "class contained all basic information/functinality of an interface conformity checked event"
    }
