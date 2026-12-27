"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorNotConform
    target = ProcessMonitorTarget()
    mothers = (MonitorNotConform, ProcessMonitorError)
    defaultValues = {
        "eventType": "processMonitorError",
        "event": "process monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of process monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a process monitor not conform error"
    }
