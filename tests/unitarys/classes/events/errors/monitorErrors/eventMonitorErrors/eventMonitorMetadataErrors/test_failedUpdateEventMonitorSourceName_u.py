"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.failedUpdateEventMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventMonitorSourceName
    target = EventMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, EventMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "eventMonitorMetadataError",
        "event": "failed update event monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update event monitor source name error"
    }
