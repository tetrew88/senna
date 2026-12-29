"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.modMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorMetadataError
    target = ModMonitorTarget()
    mothers = (MonitorMetadataError, ModMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "modMonitorMetadataError",
        "event": "mod monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a mod monitor metadata error"
    }
