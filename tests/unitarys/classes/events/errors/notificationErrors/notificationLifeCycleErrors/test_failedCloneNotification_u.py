"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedCloneNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneNotification
    target = NotificationTarget()
    mothers = (NotificationLifeCycleError,)
    defaultValues = {
        "eventType": "notificationLifeCycleError",
        "event": "failed clone notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone notification error",
        "classDescription": "class contained all basic information/functinality of a failed clone notification error"
    }
