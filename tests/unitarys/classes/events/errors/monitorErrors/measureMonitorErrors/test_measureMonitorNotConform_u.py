"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorNotConform
    target = MeasureMonitorTarget()
    mothers = (MonitorNotConform, MeasureMonitorError)
    defaultValues = {
        "eventType": "measureMonitorError",
        "event": "measure monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of measure monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a measure monitor not conform error"
    }