"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.failedUpdateModMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModMonitorSourceName
    target = ModMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, ModMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "modMonitorMetadataError",
        "event": "failed update mod monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update mod monitor source name error"
    }
