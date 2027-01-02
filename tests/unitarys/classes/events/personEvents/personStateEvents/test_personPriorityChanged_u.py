"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPriorityChanged
    target = PersonTarget()
    mothers = (PersonStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "personStateEvent",
        "event": "person priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person priority changed event",
        "classDescription": "class contained all basic information/functinality of a person priority changed event"
    }
