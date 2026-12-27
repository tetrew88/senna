"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.failedUpdateMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMonitorIdentity
    target = MonitorTarget()
    mothers = (MonitorMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "monitorMetadataError",
        "event": "failed update monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update monitor identity error"
    }
