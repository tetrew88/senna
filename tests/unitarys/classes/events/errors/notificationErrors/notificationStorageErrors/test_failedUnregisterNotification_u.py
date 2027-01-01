"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedUnregisterNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterNotification
    target = NotificationTarget()
    mothers = (NotificationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "notificationStorageError",
        "event": "failed unregister notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister notification error",
        "classDescription": "class contained all basic information/functinality of a failed unregister notification error"
    }
