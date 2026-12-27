"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorAttributeNotConform
    target = SystemMonitorTarget()
    mothers = (MonitorAttributeNotConform, SystemMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "systemMonitorError",
        "event": "system monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of system monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a system monitor attribute not conform error"
    }
