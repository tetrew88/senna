"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorCreated
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorCreated, ApplicationMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleEvent",
        "event": "application monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor created event",
        "classDescription": "class contained all basic information/functinality of an application monitor created event"
    }
