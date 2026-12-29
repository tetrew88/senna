"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorExtraDataUpdated
    target = ModMonitorTarget()
    mothers = (MonitorExtraDataUpdated, ModMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "modMonitorMetadataEvent",
        "event": "mod monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a mod monitor extra data updated event"
    }
