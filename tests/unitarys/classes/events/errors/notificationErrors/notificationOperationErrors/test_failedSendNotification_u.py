"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.failedSendNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSendNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSendNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSendNotification
    target = NotificationTarget()
    mothers = (NotificationOperationError,)
    defaultValues = {
        "notificationOperation": "send",
        "eventType": "notificationOperationError",
        "event": "failed send notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed send notification error",
        "classDescription": "class contained all basic information/functinality of a failed send notification error"
    }
