"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessLocked
    target = PersonAccessTarget()
    mothers = (PersonAccessStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAccessStateEvent",
        "event": "person access locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access locked event",
        "classDescription": "class contained all basic information/functinality of a person access locked event"
    }
