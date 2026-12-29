"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorDescriptionUpdated
    target = ModMonitorTarget()
    mothers = (MonitorDescriptionUpdated, ModMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "modMonitorMetadataEvent",
        "event": "mod monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a mod monitor description updated event"
    }
