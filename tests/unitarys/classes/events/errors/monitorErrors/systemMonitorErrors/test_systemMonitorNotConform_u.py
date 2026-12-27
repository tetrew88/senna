"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorNotConform
    target = SystemMonitorTarget()
    mothers = (MonitorNotConform, SystemMonitorError)
    defaultValues = {
        "eventType": "systemMonitorError",
        "event": "system monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of system monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a system monitor not conform error"
    }
