"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationSerializationErrors.failedSerializeNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeNotification
    target = NotificationTarget()
    mothers = (NotificationSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "notificationSerializationError",
        "event": "failed serialize notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize notification error",
        "classDescription": "class contained all basic information/functinality of a failed serialize notification error"
    }
