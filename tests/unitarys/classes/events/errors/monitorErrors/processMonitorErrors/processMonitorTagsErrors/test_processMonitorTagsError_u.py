"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.processMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorTagsError
    target = ProcessMonitorTarget()
    mothers = (MonitorTagsError, ProcessMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "processMonitorTagsError",
        "event": "process monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process monitor tags error",
        "classDescription": "class contained all basic information/functinality of a process monitor tags error"
    }
