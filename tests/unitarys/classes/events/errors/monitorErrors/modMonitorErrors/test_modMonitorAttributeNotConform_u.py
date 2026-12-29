"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorAttributeNotConform
    target = ModMonitorTarget()
    mothers = (MonitorAttributeNotConform, ModMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "modMonitorError",
        "event": "mod monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of mod monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a mod monitor attribute not conform error"
    }
