"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorOperationEvents.monitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorOperationEvent
    target = MonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "monitorAction": "",
        "eventType": "monitorOperationEvent",
        "event": "monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor operation event",
        "classDescription": "class contained all basic information/functinality of all monitor operation event of the core"
    }
