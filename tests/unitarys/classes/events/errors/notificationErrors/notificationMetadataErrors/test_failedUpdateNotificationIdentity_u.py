"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNotificationIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNotificationIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNotificationIdentity
    target = NotificationTarget()
    mothers = (NotificationMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "notificationMetadataError",
        "event": "failed update notification identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update notification identity error",
        "classDescription": "class contained all basic information/functinality of a failed update notification identity error"
    }
