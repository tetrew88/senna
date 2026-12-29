"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorStateChanged
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorStateChanged, ApplicationMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "applicationMonitorStateEvent",
        "event": "application monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor state changed event",
        "classDescription": "class contained all basic information/functinality of an application monitor state changed event"
    }
