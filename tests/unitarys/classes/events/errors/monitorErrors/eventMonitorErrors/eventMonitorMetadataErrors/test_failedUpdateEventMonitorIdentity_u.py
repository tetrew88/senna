"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.failedUpdateEventMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventMonitorIdentity
    target = EventMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, EventMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "eventMonitorMetadataError",
        "event": "failed update event monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update event monitor identity error"
    }
