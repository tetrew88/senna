"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.eventMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorMetadataError
    target = EventMonitorTarget()
    mothers = (MonitorMetadataError, EventMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "eventMonitorMetadataError",
        "event": "event monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event monitor metadata error",
        "classDescription": "class contained all basic information/functinality of an event monitor metadata error"
    }
