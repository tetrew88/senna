"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorAttributeNotConform
    target = ProcessMonitorTarget()
    mothers = (MonitorAttributeNotConform, ProcessMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "processMonitorError",
        "event": "process monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of process monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a process monitor attribute not conform error"
    }
