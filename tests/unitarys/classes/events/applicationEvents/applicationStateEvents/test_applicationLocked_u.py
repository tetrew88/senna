"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationLocked
    target = ApplicationTarget()
    mothers = (ApplicationStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationStateEvent",
        "event": "application locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application locked event",
        "classDescription": "class contained all basic information/functinality of an application locked event"
    }
