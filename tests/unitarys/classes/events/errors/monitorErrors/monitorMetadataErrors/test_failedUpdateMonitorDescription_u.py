"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.failedUpdateMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMonitorDescription
    target = MonitorTarget()
    mothers = (MonitorMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "monitorMetadataError",
        "event": "failed update monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update monitor description error"
    }
