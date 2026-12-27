"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.failedUpdateProcessMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessMonitorExtraData
    target = ProcessMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, ProcessMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "processMonitorMetadataError",
        "event": "failed update process monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update process monitor extra data error"
    }
