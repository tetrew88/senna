"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorModificationDenied
    target = ModMonitorTarget()
    mothers = (MonitorModificationDenied, ModMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "modMonitorStateEvent",
        "event": "mod monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of mod monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a mod monitor modification denied event"
    }
