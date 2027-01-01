"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.notificationNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationNotFound
    target = NotificationTarget()
    mothers = (NotificationOperationError,)
    defaultValues = {
        "notificationOperation": "search",
        "eventType": "notificationOperationError",
        "event": "notification not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of notification not found error",
        "classDescription": "class contained all basic information/functinality of a notification not found error"
    }
