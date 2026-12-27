"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.failedUpdateMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMonitorSourceName
    target = MonitorTarget()
    mothers = (MonitorMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "monitorMetadataError",
        "event": "failed update monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update monitor source name error"
    }
