"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedRegisterNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterNotification
    target = NotificationTarget()
    mothers = (NotificationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "notificationStorageError",
        "event": "failed register notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register notification error",
        "classDescription": "class contained all basic information/functinality of a failed register notification error"
    }
