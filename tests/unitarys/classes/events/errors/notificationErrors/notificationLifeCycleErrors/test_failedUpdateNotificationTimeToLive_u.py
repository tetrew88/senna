"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedUpdateNotificationTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNotificationTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNotificationTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNotificationTimeToLive
    target = NotificationTarget()
    mothers = (NotificationLifeCycleError,)
    defaultValues = {
        "eventType": "notificationLifeCycleError",
        "event": "failed update notification time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update notification time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update notification time to live error"
    }
