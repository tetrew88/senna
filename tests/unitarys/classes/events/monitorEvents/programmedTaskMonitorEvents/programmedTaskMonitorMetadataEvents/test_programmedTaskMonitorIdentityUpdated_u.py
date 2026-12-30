"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorIdentityUpdated
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorIdentityUpdated, ProgrammedTaskMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "programmedTaskMonitorMetadataEvent",
        "event": "programmed task monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor identity updated event"
    }
