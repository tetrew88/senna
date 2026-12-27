"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorMetadataEvent
    target = MonitorTarget()
    mothers = (ClassMetadataEvent, MonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "monitorMetadataEvent",
        "event": "monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a monitor metadata event"
    }
