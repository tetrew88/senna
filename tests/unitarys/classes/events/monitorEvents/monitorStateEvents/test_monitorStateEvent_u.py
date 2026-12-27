"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorStateEvent
    target = MonitorTarget()
    mothers = (ClassStateEvent, MonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "monitorStateEvent",
        "event": "monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor state event",
        "classDescription": "class contained all basic information/functinality of a monitor state event"
    }
