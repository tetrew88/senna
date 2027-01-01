"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationAccessEvents.notificationInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationInspected
    target = NotificationTarget()
    mothers = (NotificationAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "notificationAccessEvent",
        "event": "notification inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification inspected event",
        "classDescription": "class contained all basic information/functinality of a notification inspected event"
    }
