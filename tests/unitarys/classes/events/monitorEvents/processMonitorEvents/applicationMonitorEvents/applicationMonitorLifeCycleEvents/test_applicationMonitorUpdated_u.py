"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorUpdated
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorUpdated, ApplicationMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleEvent",
        "event": "application monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor updated event",
        "classDescription": "class contained all basic information/functinality of an application monitor updated event"
    }
