"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorLocked
    target = MonitorTarget()
    mothers = (MonitorStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "monitorStateEvent",
        "event": "monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor locked event",
        "classDescription": "class contained all basic information/functinality of a monitor locked event"
    }
