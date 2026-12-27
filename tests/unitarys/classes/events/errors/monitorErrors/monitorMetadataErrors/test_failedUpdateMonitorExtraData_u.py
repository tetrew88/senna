"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.failedUpdateMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMonitorExtraData
    target = MonitorTarget()
    mothers = (MonitorMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "monitorMetadataError",
        "event": "failed update monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update monitor extra data error"
    }
