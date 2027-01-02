"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessDisabled
    target = PersonAccessTarget()
    mothers = (PersonAccessStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAccessStateEvent",
        "event": "person access disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access disabled event",
        "classDescription": "class contained all basic information/functinality of a person access disabled event"
    }
