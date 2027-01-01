"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.notificationOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationOperationError
    target = NotificationTarget()
    mothers = (NotificationOperationEvent, NotificationError)
    defaultValues = {
        "notificationOperation": "",
        "eventType": "notificationOperationError",
        "event": "notification operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification operation error",
        "classDescription": "class contained all basic information/functinality of all notification operation error of the core"
    }
