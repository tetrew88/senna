"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonLocked
    target = PersonTarget()
    mothers = (PersonStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personStateEvent",
        "event": "person locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person locked event",
        "classDescription": "class contained all basic information/functinality of a person locked event"
    }
