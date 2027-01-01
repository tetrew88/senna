"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.notificationAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationAlreadyExists
    target = NotificationTarget()
    mothers = (NotificationOperationError,)
    defaultValues = {
        "notificationOperation": "register",
        "eventType": "notificationOperationError",
        "event": "notification already exists",
        "eventCode": CODE_CONFLICT,
        "eventLevel": 2,
        "description": "instance of notification already exists error",
        "classDescription": "class contained all basic information/functinality of a notification already exists error"
    }
