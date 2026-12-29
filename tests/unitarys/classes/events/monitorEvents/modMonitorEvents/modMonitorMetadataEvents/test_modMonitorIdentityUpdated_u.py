"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorIdentityUpdated
    target = ModMonitorTarget()
    mothers = (MonitorIdentityUpdated, ModMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "modMonitorMetadataEvent",
        "event": "mod monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a mod monitor identity updated event"
    }
