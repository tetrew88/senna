"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationCloned import *
from tests.commons.commonOperationTests_u import *

class Test_notificationCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the NotificationCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = NotificationCloned
    target = NotificationTarget()
    mothers = (NotificationLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "notificationLifeCycleEvent",
        "event": "notification cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification cloned event",
        "classDescription": "class contained all basic information/functinality of a notification cloned event"
    }
