"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationNotConform
    target = NotificationTarget()
    mothers = (ClassNotConform, NotificationError)
    defaultValues = {
        "eventType": "notificationError",
        "event": "notification not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of notification not conform error",
        "classDescription": "class contained all basic information/functinality of a notification not conform error"
    }
