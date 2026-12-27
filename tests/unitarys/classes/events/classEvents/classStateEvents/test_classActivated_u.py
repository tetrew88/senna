"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_classActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassActivated
    target = MainClassTarget()
    mothers = (ClassStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "classStateEvent",
        "event": "class activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class activated event",
        "classDescription": "class contained all basic information/functinality of a class activated event"
    }
