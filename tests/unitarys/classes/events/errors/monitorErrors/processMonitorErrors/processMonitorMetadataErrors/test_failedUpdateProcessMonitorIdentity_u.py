"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.failedUpdateProcessMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessMonitorIdentity
    target = ProcessMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, ProcessMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "processMonitorMetadataError",
        "event": "failed update process monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update process monitor identity error"
    }
