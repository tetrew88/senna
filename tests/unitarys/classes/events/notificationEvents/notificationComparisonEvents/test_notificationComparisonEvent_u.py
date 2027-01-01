"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationComparisonEvents.notificationComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_notificationComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the NotificationComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = NotificationComparisonEvent
    target = NotificationTarget()
    mothers = (ClassComparisonEvent, NotificationEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "notificationComparisonEvent",
        "event": "notification comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification comparison event",
        "classDescription": "class contained all basic information/functinality of a notification comparison event"
    }
