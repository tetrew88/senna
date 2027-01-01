"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNotificationSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNotificationSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNotificationSourceName
    target = NotificationTarget()
    mothers = (NotificationMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "notificationMetadataError",
        "event": "failed update notification source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update notification source name error",
        "classDescription": "class contained all basic information/functinality of a failed update notification source name error"
    }
