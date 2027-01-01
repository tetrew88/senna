"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationSent import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationSent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationSent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationSent
    target = NotificationTarget()
    mothers = (NotificationOperationEvent,)
    defaultValues = {
        "notificationOperation": "send",
        "eventType": "notificationOperationEvent",
        "event": "notification sent",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification sent event",
        "classDescription": "class contained all basic information/functinality of a notification sent event"
    }
