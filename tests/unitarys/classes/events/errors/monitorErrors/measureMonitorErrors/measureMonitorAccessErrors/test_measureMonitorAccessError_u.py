"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.measureMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorAccessError
    target = MeasureMonitorTarget()
    mothers = (MonitorAccessError, MeasureMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "measureMonitorAccessError",
        "event": "measure monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of measure monitor access error",
        "classDescription": "class contained all basic information/functinality of a measure monitor access error"
    }