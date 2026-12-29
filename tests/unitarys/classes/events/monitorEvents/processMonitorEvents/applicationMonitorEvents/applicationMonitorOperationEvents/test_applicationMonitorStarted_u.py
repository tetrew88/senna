"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorStarted
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorStarted, ApplicationMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "applicationMonitorOperationEvent",
        "event": "application monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor started event",
        "classDescription": "class contained all basic information/functinality of an application monitor started event"
    }
