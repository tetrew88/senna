"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorAttributeNotConform
    target = MeasureMonitorTarget()
    mothers = (MonitorAttributeNotConform, MeasureMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "measureMonitorError",
        "event": "measure monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of measure monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a measure monitor attribute not conform error"
    }