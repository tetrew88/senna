"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_classModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassModificationDenied
    target = MainClassTarget()
    mothers = (ClassStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "classStateEvent",
        "event": "class modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of class modification denied event",
        "classDescription": "class contained all basic information/functinality of a class modification denied event"
    }
