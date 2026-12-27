"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorCreated
    target = MonitorTarget()
    mothers = (MonitorLifeCycleEvent,)
    defaultValues = {
        "eventType": "monitorLifeCycleEvent",
        "event": "monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor created event",
        "classDescription": "class contained all basic information/functinality of a monitor created event"
    }
