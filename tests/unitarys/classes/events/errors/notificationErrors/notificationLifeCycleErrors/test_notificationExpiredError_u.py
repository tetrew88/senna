"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.notificationExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationExpiredError
    target = NotificationTarget()
    mothers = (NotificationLifeCycleError,)
    defaultValues = {
        "eventType": "notificationLifeCycleError",
        "event": "notification expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of notification expired error",
        "classDescription": "class contained all basic information/functinality of a notification expired error"
    }
