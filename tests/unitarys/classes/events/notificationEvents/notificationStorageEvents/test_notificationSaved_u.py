"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationSaved
    target = NotificationTarget()
    mothers = (NotificationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "notificationStorageEvent",
        "event": "notification saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification saved event",
        "classDescription": "class contained all basic information/functinality of a notification saved event"
    }
