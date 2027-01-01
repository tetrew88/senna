"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.failedUpdateMeasureMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureMonitorIdentity
    target = MeasureMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, MeasureMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "measureMonitorMetadataError",
        "event": "failed update measure monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update measure monitor identity error"
    }