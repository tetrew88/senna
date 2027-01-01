"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationModificationDenied
    target = NotificationTarget()
    mothers = (NotificationStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "notificationStateEvent",
        "event": "notification modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of notification modification denied event",
        "classDescription": "class contained all basic information/functinality of a notification modification denied event"
    }
