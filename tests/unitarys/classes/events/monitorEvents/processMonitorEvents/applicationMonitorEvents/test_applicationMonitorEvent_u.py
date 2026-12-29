"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorEvent
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorEvent,)
    defaultValues = {
        "eventType": "applicationMonitorEvent",
        "event": "application monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor event",
        "classDescription": "class contained all basic information/functinality of all application monitor event of the core"
    }
