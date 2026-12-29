"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.failedUpdateModMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModMonitorExtraData
    target = ModMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, ModMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "modMonitorMetadataError",
        "event": "failed update mod monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update mod monitor extra data error"
    }
