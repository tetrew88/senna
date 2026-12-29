"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorActivated
    target = ModMonitorTarget()
    mothers = (MonitorActivated, ModMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "modMonitorStateEvent",
        "event": "mod monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor activated event",
        "classDescription": "class contained all basic information/functinality of a mod monitor activated event"
    }
