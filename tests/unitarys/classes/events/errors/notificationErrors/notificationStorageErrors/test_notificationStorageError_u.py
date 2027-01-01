"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.notificationStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationStorageError
    target = NotificationTarget()
    mothers = (ClassStorageError, NotificationError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "notificationStorageError",
        "event": "notification storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of notification storage error",
        "classDescription": "class contained all basic information/functinality of all notification storage error of the core"
    }
