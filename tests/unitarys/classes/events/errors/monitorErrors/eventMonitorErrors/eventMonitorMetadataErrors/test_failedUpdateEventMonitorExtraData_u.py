"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.failedUpdateEventMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventMonitorExtraData
    target = EventMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, EventMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "eventMonitorMetadataError",
        "event": "failed update event monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update event monitor extra data error"
    }
