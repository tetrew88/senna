"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationAttributeNotConform
    target = NotificationTarget()
    mothers = (ClassAttributeNotConform, NotificationError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "notificationError",
        "event": "notification attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of notification attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a notification attribute not conform error"
    }
