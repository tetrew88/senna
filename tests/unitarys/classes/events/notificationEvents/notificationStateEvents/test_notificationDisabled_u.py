"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationDisabled
    target = NotificationTarget()
    mothers = (NotificationStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "notificationStateEvent",
        "event": "notification disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification disabled event",
        "classDescription": "class contained all basic information/functinality of a notification disabled event"
    }
