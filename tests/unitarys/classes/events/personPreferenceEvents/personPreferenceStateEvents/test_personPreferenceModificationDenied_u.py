"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceModificationDenied
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "personPreferenceStateEvent",
        "event": "person preference modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of person preference modification denied event",
        "classDescription": "class contained all basic information/functinality of a person preference modification denied event"
    }
