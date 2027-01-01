"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationComparisonEvents.notificationDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_notificationDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the NotificationDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = NotificationDiffChecked
    target = NotificationTarget()
    mothers = (NotificationComparisonEvent,)
    hiddenAttributes = ("notificationActions",)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "notificationComparisonEvent",
        "event": "notification diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification diff checked event",
        "classDescription": "class contained all basic information/functinality of a notification diff checked event"
    }
