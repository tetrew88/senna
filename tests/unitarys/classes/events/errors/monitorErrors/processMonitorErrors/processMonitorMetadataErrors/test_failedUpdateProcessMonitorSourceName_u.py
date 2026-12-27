"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.failedUpdateProcessMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessMonitorSourceName
    target = ProcessMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, ProcessMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "processMonitorMetadataError",
        "event": "failed update process monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update process monitor source name error"
    }
