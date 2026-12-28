"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationStateEvent
    target = ApplicationTarget()
    mothers = (ClassStateEvent, ApplicationEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "applicationStateEvent",
        "event": "application state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application state event",
        "classDescription": "class contained all basic information/functinality of an application state event"
    }
