"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorAccessEvents.programmedTaskMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorInspected
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorInspected, ProgrammedTaskMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "programmedTaskMonitorAccessEvent",
        "event": "programmed task monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor inspected event"
    }
