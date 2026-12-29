"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorSourceNameUpdated
    target = ModMonitorTarget()
    mothers = (MonitorSourceNameUpdated, ModMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "modMonitorMetadataEvent",
        "event": "mod monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a mod monitor source name updated event"
    }
