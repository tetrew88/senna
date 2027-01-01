"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedCreateNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateNotification
    target = NotificationTarget()
    mothers = (NotificationLifeCycleError,)
    defaultValues = {
        "eventType": "notificationLifeCycleError",
        "event": "failed create notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create notification error",
        "classDescription": "class contained all basic information/functinality of a failed create notification error"
    }
