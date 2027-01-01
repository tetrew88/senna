"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorError
    target = MeasureMonitorTarget()
    mothers = (MeasureMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "measureMonitorError",
        "event": "measure monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor error",
        "classDescription": "class contained all basic information/functinality of all measure monitor error of the core"
    }