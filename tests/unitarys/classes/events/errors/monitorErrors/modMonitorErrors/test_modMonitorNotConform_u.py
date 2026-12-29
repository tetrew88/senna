"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorNotConform
    target = ModMonitorTarget()
    mothers = (MonitorNotConform, ModMonitorError)
    defaultValues = {
        "eventType": "modMonitorError",
        "event": "mod monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of mod monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a mod monitor not conform error"
    }
