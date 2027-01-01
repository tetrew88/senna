"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationActivated
    target = NotificationTarget()
    mothers = (NotificationStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "notificationStateEvent",
        "event": "notification activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification activated event",
        "classDescription": "class contained all basic information/functinality of a notification activated event"
    }
