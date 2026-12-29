"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorDisabled
    target = ModMonitorTarget()
    mothers = (MonitorDisabled, ModMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "modMonitorStateEvent",
        "event": "mod monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a mod monitor disabled event"
    }
