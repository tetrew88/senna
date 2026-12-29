"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorStateEvent
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorStateEvent, ApplicationMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "applicationMonitorStateEvent",
        "event": "application monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor state event",
        "classDescription": "class contained all basic information/functinality of an application monitor state event"
    }
