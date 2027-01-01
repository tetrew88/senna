"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationUnregistered
    target = NotificationTarget()
    mothers = (NotificationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "notificationStorageEvent",
        "event": "notification unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification unregistered event",
        "classDescription": "class contained all basic information/functinality of a notification unregistered event"
    }
