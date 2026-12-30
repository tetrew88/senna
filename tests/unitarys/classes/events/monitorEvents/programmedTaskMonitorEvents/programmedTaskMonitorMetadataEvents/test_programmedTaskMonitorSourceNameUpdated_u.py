"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorSourceNameUpdated
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorSourceNameUpdated, ProgrammedTaskMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "programmedTaskMonitorMetadataEvent",
        "event": "programmed task monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor source name updated event"
    }
