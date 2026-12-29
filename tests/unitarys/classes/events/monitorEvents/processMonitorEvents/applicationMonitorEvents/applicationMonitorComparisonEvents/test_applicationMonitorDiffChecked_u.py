"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorComparisonEvents.applicationMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_applicationMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ApplicationMonitorDiffChecked
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorDiffChecked, ApplicationMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationMonitorComparisonEvent",
        "event": "application monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of an application monitor diff checked event"
    }
