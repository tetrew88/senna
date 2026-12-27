"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorOperationEvents.monitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorStarted
    target = MonitorTarget()
    mothers = (MonitorOperationEvent,)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "monitorOperationEvent",
        "event": "monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor started event",
        "classDescription": "class contained all basic information/functinality of a monitor started event"
    }
