"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_classDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassDisabled
    target = MainClassTarget()
    mothers = (ClassStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "classStateEvent",
        "event": "class disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class disabled event",
        "classDescription": "class contained all basic information/functinality of a class disabled event"
    }
