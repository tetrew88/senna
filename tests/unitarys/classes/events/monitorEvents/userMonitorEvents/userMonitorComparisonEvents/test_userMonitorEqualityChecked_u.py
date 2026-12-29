"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorComparisonEvents.userMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_userMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = UserMonitorEqualityChecked
    target = UserMonitorTarget()
    mothers = (MonitorEqualityChecked, UserMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userMonitorComparisonEvent",
        "event": "user monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a user monitor equality checked event"
    }
