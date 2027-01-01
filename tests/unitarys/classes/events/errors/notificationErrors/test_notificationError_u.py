"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationError
    target = NotificationTarget()
    mothers = (NotificationEvent, ClassError)
    defaultValues = {
        "eventType": "notificationError",
        "event": "notification error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification error",
        "classDescription": "class contained all basic information/functinality of all notification error of the core"
    }
