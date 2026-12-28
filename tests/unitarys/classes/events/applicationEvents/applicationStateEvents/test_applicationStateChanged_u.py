"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationStateChanged
    target = ApplicationTarget()
    mothers = (ApplicationStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "applicationStateEvent",
        "event": "application state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application state changed event",
        "classDescription": "class contained all basic information/functinality of an application state changed event"
    }
