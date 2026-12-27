"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorPriorityChanged
    target = MonitorTarget()
    mothers = (MonitorStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "monitorStateEvent",
        "event": "monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a monitor priority changed event"
    }
