"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.failedUpdateProcessMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessMonitorDescription
    target = ProcessMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, ProcessMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "processMonitorMetadataError",
        "event": "failed update process monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update process monitor description error"
    }
