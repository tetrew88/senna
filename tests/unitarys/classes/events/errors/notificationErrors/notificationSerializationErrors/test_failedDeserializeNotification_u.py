"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationSerializationErrors.failedDeserializeNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeNotification
    target = NotificationTarget()
    mothers = (NotificationSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "notificationSerializationError",
        "event": "failed deserialize notification",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize notification error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize notification error"
    }
