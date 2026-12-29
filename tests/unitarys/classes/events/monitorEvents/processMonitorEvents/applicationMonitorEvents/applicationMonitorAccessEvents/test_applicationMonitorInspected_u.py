"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorAccessEvents.applicationMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorInspected
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorInspected, ApplicationMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "applicationMonitorAccessEvent",
        "event": "application monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor inspected event",
        "classDescription": "class contained all basic information/functinality of an application monitor inspected event"
    }
