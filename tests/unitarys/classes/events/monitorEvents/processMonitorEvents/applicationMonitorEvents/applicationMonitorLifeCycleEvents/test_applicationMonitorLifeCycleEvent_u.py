"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorLifeCycleEvent
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorLifeCycleEvent, ApplicationMonitorEvent)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleEvent",
        "event": "application monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of an application monitor life cycle event"
    }
