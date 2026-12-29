"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.failedUpdateModMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModMonitorIdentity
    target = ModMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, ModMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "modMonitorMetadataError",
        "event": "failed update mod monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update mod monitor identity error"
    }
