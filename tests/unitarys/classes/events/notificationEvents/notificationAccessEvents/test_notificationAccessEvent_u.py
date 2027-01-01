"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationAccessEvents.notificationAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationAccessEvent
    target = NotificationTarget()
    mothers = (ClassAccessEvent, NotificationEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "notificationAccessEvent",
        "event": "notification access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification access event",
        "classDescription": "class contained all basic information/functinality of a notification access event"
    }
