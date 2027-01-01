"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationConformityChecked
    target = NotificationTarget()
    mothers = (NotificationStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "notificationStateEvent",
        "event": "notification conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification conformity checked event",
        "classDescription": "class contained all basic information/functinality of a notification conformity checked event"
    }
