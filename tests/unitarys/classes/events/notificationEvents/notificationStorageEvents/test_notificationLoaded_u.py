"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationLoaded
    target = NotificationTarget()
    mothers = (NotificationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "notificationStorageEvent",
        "event": "notification loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification loaded event",
        "classDescription": "class contained all basic information/functinality of a notification loaded event"
    }
