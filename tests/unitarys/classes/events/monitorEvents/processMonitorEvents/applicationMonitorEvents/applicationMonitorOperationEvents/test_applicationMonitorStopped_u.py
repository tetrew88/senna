"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorStopped
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorStopped, ApplicationMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "applicationMonitorOperationEvent",
        "event": "application monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor stopped event",
        "classDescription": "class contained all basic information/functinality of an application monitor stopped event"
    }
