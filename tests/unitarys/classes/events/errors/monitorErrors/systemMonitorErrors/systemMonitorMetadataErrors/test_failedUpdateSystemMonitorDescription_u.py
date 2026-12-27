"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.failedUpdateSystemMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemMonitorDescription
    target = SystemMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, SystemMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "systemMonitorMetadataError",
        "event": "failed update system monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update system monitor description error"
    }
