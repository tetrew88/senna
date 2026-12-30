"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorDescriptionUpdated
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorDescriptionUpdated, ProgrammedTaskMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "programmedTaskMonitorMetadataEvent",
        "event": "programmed task monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor description updated event"
    }
