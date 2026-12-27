"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorUpdated
    target = MonitorTarget()
    mothers = (MonitorLifeCycleEvent,)
    defaultValues = {
        "eventType": "monitorLifeCycleEvent",
        "event": "monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor updated event",
        "classDescription": "class contained all basic information/functinality of a monitor updated event"
    }
