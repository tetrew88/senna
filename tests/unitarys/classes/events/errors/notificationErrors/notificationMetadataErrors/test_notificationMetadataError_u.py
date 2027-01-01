"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.notificationMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationMetadataError
    target = NotificationTarget()
    mothers = (ClassMetadataError, NotificationError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "notificationMetadataError",
        "event": "notification metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of notification metadata error",
        "classDescription": "class contained all basic information/functinality of all notification metadata error of the core"
    }
