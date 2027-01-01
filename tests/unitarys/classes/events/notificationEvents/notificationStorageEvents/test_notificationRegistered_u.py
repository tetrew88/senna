"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationRegistered
    target = NotificationTarget()
    mothers = (NotificationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "notificationStorageEvent",
        "event": "notification registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification registered event",
        "classDescription": "class contained all basic information/functinality of a notification registered event"
    }
