"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorExtraDataUpdated
    target = MonitorTarget()
    mothers = (MonitorMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "monitorMetadataEvent",
        "event": "monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a monitor extra data updated event"
    }
