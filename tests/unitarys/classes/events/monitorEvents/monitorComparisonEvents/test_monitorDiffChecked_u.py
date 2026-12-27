"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorComparisonEvents.monitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_monitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the MonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = MonitorDiffChecked
    target = MonitorTarget()
    mothers = (MonitorComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "monitorComparisonEvent",
        "event": "monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a monitor diff checked event"
    }
