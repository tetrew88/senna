"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.failedUpdateModMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModMonitorDescription
    target = ModMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, ModMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "modMonitorMetadataError",
        "event": "failed update mod monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update mod monitor description error"
    }
