"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_classConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassConformityChecked
    target = MainClassTarget()
    mothers = (ClassStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "classStateEvent",
        "event": "class conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class conformity checked event",
        "classDescription": "class contained all basic information/functinality of a class conformity checked event"
    }
