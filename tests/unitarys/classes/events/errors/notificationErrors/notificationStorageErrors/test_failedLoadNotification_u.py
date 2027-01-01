"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedLoadNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadNotification
    target = NotificationTarget()
    mothers = (NotificationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "notificationStorageError",
        "event": "failed load notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load notification error",
        "classDescription": "class contained all basic information/functinality of a failed load notification error"
    }
