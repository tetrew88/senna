"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonConformityChecked
    target = PersonTarget()
    mothers = (PersonStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "personStateEvent",
        "event": "person conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person conformity checked event",
        "classDescription": "class contained all basic information/functinality of a person conformity checked event"
    }
