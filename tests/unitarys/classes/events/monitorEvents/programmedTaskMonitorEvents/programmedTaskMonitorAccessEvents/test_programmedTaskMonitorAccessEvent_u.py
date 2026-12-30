"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorAccessEvents.programmedTaskMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorAccessEvent
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorAccessEvent, ProgrammedTaskMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "programmedTaskMonitorAccessEvent",
        "event": "programmed task monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor access event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor access event"
    }
