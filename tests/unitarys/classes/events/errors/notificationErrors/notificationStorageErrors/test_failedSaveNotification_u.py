"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedSaveNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveNotification
    target = NotificationTarget()
    mothers = (NotificationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "notificationStorageError",
        "event": "failed save notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save notification error",
        "classDescription": "class contained all basic information/functinality of a failed save notification error"
    }
