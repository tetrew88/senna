"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_classLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassLocked
    target = MainClassTarget()
    mothers = (ClassStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "classStateEvent",
        "event": "class locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class locked event",
        "classDescription": "class contained all basic information/functinality of a class locked event"
    }
