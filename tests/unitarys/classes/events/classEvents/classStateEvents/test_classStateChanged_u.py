"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_classStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassStateChanged
    target = MainClassTarget()
    mothers = (ClassStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "classStateEvent",
        "event": "class state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class state changed event",
        "classDescription": "class contained all basic information/functinality of a class state changed event"
    }
