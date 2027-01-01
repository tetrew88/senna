"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNotificationExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNotificationExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNotificationExtraData
    target = NotificationTarget()
    mothers = (NotificationMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "notificationMetadataError",
        "event": "failed update notification extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update notification extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update notification extra data error"
    }
