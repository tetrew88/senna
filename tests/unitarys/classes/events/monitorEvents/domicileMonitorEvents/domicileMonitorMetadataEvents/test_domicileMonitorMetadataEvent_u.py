"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorMetadataEvent
    target = DomicileMonitorTarget()
    mothers = (MonitorMetadataEvent, DomicileMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "domicileMonitorMetadataEvent",
        "event": "domicile monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor metadata event"
    }