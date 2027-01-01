"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.measureMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorExpiredError
    target = MeasureMonitorTarget()
    mothers = (MonitorExpiredError, MeasureMonitorLifeCycleError)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleError",
        "event": "measure monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of measure monitor expired error",
        "classDescription": "class contained all basic information/functinality of a measure monitor expired error"
    }