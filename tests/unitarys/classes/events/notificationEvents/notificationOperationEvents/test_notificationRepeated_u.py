"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationRepeated import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationRepeated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationRepeated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationRepeated
    target = NotificationTarget()
    mothers = (NotificationOperationEvent,)
    defaultValues = {
        "notificationOperation": "repeat",
        "eventType": "notificationOperationEvent",
        "event": "notification repeated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification repeated event",
        "classDescription": "class contained all basic information/functinality of a notification repeated event"
    }
