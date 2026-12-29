"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorAccessEvents.applicationMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorAccessEvent
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorAccessEvent, ApplicationMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "applicationMonitorAccessEvent",
        "event": "application monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor access event",
        "classDescription": "class contained all basic information/functinality of an application monitor access event"
    }
