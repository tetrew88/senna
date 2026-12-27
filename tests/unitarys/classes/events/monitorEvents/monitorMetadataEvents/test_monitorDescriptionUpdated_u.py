"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorDescriptionUpdated
    target = MonitorTarget()
    mothers = (MonitorMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "monitorMetadataEvent",
        "event": "monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a monitor description updated event"
    }
