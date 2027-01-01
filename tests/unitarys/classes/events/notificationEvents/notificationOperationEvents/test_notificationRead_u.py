"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationRead
    target = NotificationTarget()
    mothers = (NotificationOperationEvent,)
    defaultValues = {
        "notificationReader": "",
        "notificationOperation": "read",
        "eventType": "notificationOperationEvent",
        "event": "notification read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification read event",
        "classDescription": "class contained all basic information/functinality of a notification read event"
    }
