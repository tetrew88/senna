"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorOperationEvent
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorOperationEvent, ApplicationMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "applicationMonitorOperationEvent",
        "event": "application monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor operation event",
        "classDescription": "class contained all basic information/functinality of an application monitor operation event"
    }
