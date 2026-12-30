"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorExtraDataUpdated
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorExtraDataUpdated, ProgrammedTaskMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "programmedTaskMonitorMetadataEvent",
        "event": "programmed task monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor extra data updated event"
    }
