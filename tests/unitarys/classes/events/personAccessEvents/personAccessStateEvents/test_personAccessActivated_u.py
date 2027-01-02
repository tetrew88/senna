"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessActivated
    target = PersonAccessTarget()
    mothers = (PersonAccessStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAccessStateEvent",
        "event": "person access activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access activated event",
        "classDescription": "class contained all basic information/functinality of a person access activated event"
    }
