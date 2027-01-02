"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_personDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonDisabled
    target = PersonTarget()
    mothers = (PersonStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personStateEvent",
        "event": "person disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person disabled event",
        "classDescription": "class contained all basic information/functinality of a person disabled event"
    }
