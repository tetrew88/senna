"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorConformityChecked
    target = MonitorTarget()
    mothers = (MonitorStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "monitorStateEvent",
        "event": "monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a monitor conformity checked event"
    }
