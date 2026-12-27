"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.failedUpdateSystemMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemMonitorExtraData
    target = SystemMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, SystemMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "systemMonitorMetadataError",
        "event": "failed update system monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update system monitor extra data error"
    }
