"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorConformityChecked
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorConformityChecked, ProgrammedTaskMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskMonitorStateEvent",
        "event": "programmed task monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor conformity checked event"
    }
