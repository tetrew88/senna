"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.processMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorMetadataError
    target = ProcessMonitorTarget()
    mothers = (MonitorMetadataError, ProcessMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "processMonitorMetadataError",
        "event": "process monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a process monitor metadata error"
    }
