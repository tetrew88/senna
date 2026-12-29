"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorExpired
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorExpired, ApplicationMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleEvent",
        "event": "application monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor expired event",
        "classDescription": "class contained all basic information/functinality of an application monitor expired event"
    }
