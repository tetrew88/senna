"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentLocked
    target = SystemComponentTarget()
    mothers = (SystemComponentStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemComponentStateEvent",
        "event": "system component locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component locked event",
        "classDescription": "class contained all basic information/functinality of a system component locked event"
    }
