"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorConformityChecked
    target = ModMonitorTarget()
    mothers = (MonitorConformityChecked, ModMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "modMonitorStateEvent",
        "event": "mod monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a mod monitor conformity checked event"
    }
