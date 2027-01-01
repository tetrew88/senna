"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedResetNotificationTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetNotificationTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetNotificationTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetNotificationTimeToLive
    target = NotificationTarget()
    mothers = (NotificationLifeCycleError,)
    defaultValues = {
        "eventType": "notificationLifeCycleError",
        "event": "failed reset notification time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset notification time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset notification time to live error"
    }
