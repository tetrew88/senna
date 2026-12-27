"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.failedUpdateSystemMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemMonitorIdentity
    target = SystemMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, SystemMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "systemMonitorMetadataError",
        "event": "failed update system monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update system monitor identity error"
    }
