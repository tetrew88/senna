"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessConformityChecked
    target = PersonAccessTarget()
    mothers = (PersonAccessStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAccessStateEvent",
        "event": "person access conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access conformity checked event",
        "classDescription": "class contained all basic information/functinality of a person access conformity checked event"
    }
