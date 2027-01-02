"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceActivated
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personPreferenceStateEvent",
        "event": "person preference activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference activated event",
        "classDescription": "class contained all basic information/functinality of a person preference activated event"
    }
