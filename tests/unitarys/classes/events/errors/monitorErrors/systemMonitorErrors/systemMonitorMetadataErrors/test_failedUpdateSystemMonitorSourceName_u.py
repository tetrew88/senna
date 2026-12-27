"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.failedUpdateSystemMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemMonitorSourceName
    target = SystemMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, SystemMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "systemMonitorMetadataError",
        "event": "failed update system monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update system monitor source name error"
    }
