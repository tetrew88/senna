"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedUpdateNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNotification
    target = NotificationTarget()
    mothers = (NotificationLifeCycleError,)
    defaultValues = {
        "eventType": "notificationLifeCycleError",
        "event": "failed update notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update notification error",
        "classDescription": "class contained all basic information/functinality of a failed update notification error"
    }
