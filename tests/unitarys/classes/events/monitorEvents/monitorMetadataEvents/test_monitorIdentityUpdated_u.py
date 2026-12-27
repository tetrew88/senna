"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorIdentityUpdated
    target = MonitorTarget()
    mothers = (MonitorMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "monitorMetadataEvent",
        "event": "monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a monitor identity updated event"
    }
