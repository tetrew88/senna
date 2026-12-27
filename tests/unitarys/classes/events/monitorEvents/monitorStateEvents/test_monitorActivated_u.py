"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorActivated
    target = MonitorTarget()
    mothers = (MonitorStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "monitorStateEvent",
        "event": "monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor activated event",
        "classDescription": "class contained all basic information/functinality of a monitor activated event"
    }
