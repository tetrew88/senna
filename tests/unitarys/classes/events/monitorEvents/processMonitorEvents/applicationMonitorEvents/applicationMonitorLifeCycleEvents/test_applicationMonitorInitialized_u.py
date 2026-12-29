"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorInitialized
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorInitialized, ApplicationMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleEvent",
        "event": "application monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor initialized event",
        "classDescription": "class contained all basic information/functinality of an application monitor initialized event"
    }
