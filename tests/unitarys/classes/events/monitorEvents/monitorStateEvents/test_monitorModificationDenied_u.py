"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorModificationDenied
    target = MonitorTarget()
    mothers = (MonitorStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "monitorStateEvent",
        "event": "monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a monitor modification denied event"
    }
