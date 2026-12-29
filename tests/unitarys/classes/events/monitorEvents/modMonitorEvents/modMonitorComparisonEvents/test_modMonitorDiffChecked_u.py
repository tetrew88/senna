"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorComparisonEvents.modMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_modMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ModMonitorDiffChecked
    target = ModMonitorTarget()
    mothers = (MonitorDiffChecked, ModMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modMonitorComparisonEvent",
        "event": "mod monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a mod monitor diff checked event"
    }
