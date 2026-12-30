"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorMetadataEvent
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorMetadataEvent, ProgrammedTaskMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "programmedTaskMonitorMetadataEvent",
        "event": "programmed task monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor metadata event"
    }
