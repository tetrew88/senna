"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorStateChanged
    target = MonitorTarget()
    mothers = (MonitorStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "monitorStateEvent",
        "event": "monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a monitor state changed event"
    }
