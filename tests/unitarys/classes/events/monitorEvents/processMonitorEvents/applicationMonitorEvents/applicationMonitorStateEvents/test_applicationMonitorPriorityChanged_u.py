"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorPriorityChanged
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorPriorityChanged, ApplicationMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "applicationMonitorStateEvent",
        "event": "application monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of an application monitor priority changed event"
    }
