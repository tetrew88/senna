"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorOperationEvents.monitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorStopped
    target = MonitorTarget()
    mothers = (MonitorOperationEvent,)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "monitorOperationEvent",
        "event": "monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a monitor stopped event"
    }
