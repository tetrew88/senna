"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNotificationDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNotificationDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNotificationDescription
    target = NotificationTarget()
    mothers = (NotificationMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "notificationMetadataError",
        "event": "failed update notification description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update notification description error",
        "classDescription": "class contained all basic information/functinality of a failed update notification description error"
    }
