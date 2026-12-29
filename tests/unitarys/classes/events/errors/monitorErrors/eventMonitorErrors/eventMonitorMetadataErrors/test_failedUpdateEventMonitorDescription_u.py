"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.failedUpdateEventMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventMonitorDescription
    target = EventMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, EventMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "eventMonitorMetadataError",
        "event": "failed update event monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update event monitor description error"
    }
