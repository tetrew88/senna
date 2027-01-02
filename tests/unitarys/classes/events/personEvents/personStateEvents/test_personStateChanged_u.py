"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonStateChanged
    target = PersonTarget()
    mothers = (PersonStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personStateEvent",
        "event": "person state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person state changed event",
        "classDescription": "class contained all basic information/functinality of a person state changed event"
    }
