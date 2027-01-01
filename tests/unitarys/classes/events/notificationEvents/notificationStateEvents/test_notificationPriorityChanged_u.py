"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationPriorityChanged
    target = NotificationTarget()
    mothers = (NotificationStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "notificationStateEvent",
        "event": "notification priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification priority changed event",
        "classDescription": "class contained all basic information/functinality of a notification priority changed event"
    }
