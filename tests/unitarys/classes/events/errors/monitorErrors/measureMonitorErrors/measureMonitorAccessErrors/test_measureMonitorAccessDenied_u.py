"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.measureMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorAccessDenied
    target = MeasureMonitorTarget()
    mothers = (MonitorAccessDenied, MeasureMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "measureMonitorAccessError",
        "event": "measure monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of measure monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a measure monitor access denied error"
    }