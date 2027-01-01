"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationSerializationErrors.notificationSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationSerializationError
    target = NotificationTarget()
    mothers = (ClassSerializationError, NotificationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "notificationSerializationError",
        "event": "notification serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of notification serialization error",
        "classDescription": "class contained all basic information/functinality of all notification serialization error of the core"
    }
