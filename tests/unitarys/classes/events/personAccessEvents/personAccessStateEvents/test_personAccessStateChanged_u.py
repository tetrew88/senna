"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessStateChanged
    target = PersonAccessTarget()
    mothers = (PersonAccessStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personAccessStateEvent",
        "event": "person access state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access state changed event",
        "classDescription": "class contained all basic information/functinality of a person access state changed event"
    }
