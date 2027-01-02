"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceConformityChecked
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "personPreferenceStateEvent",
        "event": "person preference conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference conformity checked event",
        "classDescription": "class contained all basic information/functinality of a person preference conformity checked event"
    }
