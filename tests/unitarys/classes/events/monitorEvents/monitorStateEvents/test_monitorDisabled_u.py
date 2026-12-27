"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorDisabled
    target = MonitorTarget()
    mothers = (MonitorStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "monitorStateEvent",
        "event": "monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a monitor disabled event"
    }
