"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorSourceNameUpdated
    target = MonitorTarget()
    mothers = (MonitorMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "monitorMetadataEvent",
        "event": "monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a monitor source name updated event"
    }
