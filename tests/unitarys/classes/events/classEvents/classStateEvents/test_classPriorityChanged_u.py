"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_classPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassPriorityChanged
    target = MainClassTarget()
    mothers = (ClassStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "classStateEvent",
        "event": "class priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class priority changed event",
        "classDescription": "class contained all basic information/functinality of a class priority changed event"
    }
