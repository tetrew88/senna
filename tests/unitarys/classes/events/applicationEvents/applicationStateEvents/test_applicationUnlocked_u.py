"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationUnlocked
    target = ApplicationTarget()
    mothers = (ApplicationStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationStateEvent",
        "event": "application unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application unlocked event",
        "classDescription": "class contained all basic information/functinality of an application unlocked event"
    }
