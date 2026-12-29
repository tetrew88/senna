"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorComparisonEvents.userMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_userMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = UserMonitorComparisonEvent
    target = UserMonitorTarget()
    mothers = (MonitorComparisonEvent, UserMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userMonitorComparisonEvent",
        "event": "user monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor comparison event",
        "classDescription": "class contained all basic information/functinality of a user monitor comparison event"
    }
