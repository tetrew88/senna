"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.systemMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorMetadataError
    target = SystemMonitorTarget()
    mothers = (MonitorMetadataError, SystemMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "systemMonitorMetadataError",
        "event": "system monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a system monitor metadata error"
    }
