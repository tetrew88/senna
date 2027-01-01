"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.failedReadNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadNotification
    target = NotificationTarget()
    mothers = (NotificationOperationError,)
    defaultValues = {
        "notificationOperation": "read",
        "eventType": "notificationOperationError",
        "event": "failed read notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read notification error",
        "classDescription": "class contained all basic information/functinality of a failed read notification error"
    }
