"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorComparisonEvents.measureMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_measureMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = MeasureMonitorDiffChecked
    target = MeasureMonitorTarget()
    mothers = (MonitorDiffChecked, MeasureMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureMonitorComparisonEvent",
        "event": "measure monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a measure monitor diff checked event"
    }