"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationComparisonEvents.notificationEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_notificationEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the NotificationEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = NotificationEqualityChecked
    target = NotificationTarget()
    mothers = (NotificationComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "notificationComparisonEvent",
        "event": "notification equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification equality checked event",
        "classDescription": "class contained all basic information/functinality of a notification equality checked event"
    }
