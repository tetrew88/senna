"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonActivated
    target = PersonTarget()
    mothers = (PersonStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personStateEvent",
        "event": "person activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person activated event",
        "classDescription": "class contained all basic information/functinality of a person activated event"
    }
