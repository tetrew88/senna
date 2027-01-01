"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedInitializeNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeNotification
    target = NotificationTarget()
    mothers = (NotificationLifeCycleError,)
    defaultValues = {
        "eventType": "notificationLifeCycleError",
        "event": "failed initialize notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize notification error",
        "classDescription": "class contained all basic information/functinality of a failed initialize notification error"
    }
