"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorExtraDataUpdated
    target = SystemMonitorTarget()
    mothers = (MonitorExtraDataUpdated, SystemMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "systemMonitorMetadataEvent",
        "event": "system monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a system monitor extra data updated event"
    }
