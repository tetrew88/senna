"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorComparisonEvents.userMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_userMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = UserMonitorDiffChecked
    target = UserMonitorTarget()
    mothers = (MonitorDiffChecked, UserMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userMonitorComparisonEvent",
        "event": "user monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a user monitor diff checked event"
    }
