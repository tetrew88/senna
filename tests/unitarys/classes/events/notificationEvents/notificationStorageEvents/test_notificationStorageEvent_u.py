"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationStorageEvent
    target = NotificationTarget()
    mothers = (ClassStorageEvent, NotificationEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "notificationStorageEvent",
        "event": "notification storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification storage event",
        "classDescription": "class contained all basic information/functinality of a notification storage event"
    }
