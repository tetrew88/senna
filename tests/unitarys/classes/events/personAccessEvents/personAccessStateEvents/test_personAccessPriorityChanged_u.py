"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessPriorityChanged
    target = PersonAccessTarget()
    mothers = (PersonAccessStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "personAccessStateEvent",
        "event": "person access priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access priority changed event",
        "classDescription": "class contained all basic information/functinality of a person access priority changed event"
    }
