"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.measureMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorLifeCycleError
    target = MeasureMonitorTarget()
    mothers = (MonitorLifeCycleError, MeasureMonitorError)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleError",
        "event": "measure monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a measure monitor life cycle error"
    }