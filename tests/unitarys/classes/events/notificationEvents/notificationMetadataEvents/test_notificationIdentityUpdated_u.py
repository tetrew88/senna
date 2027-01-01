"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationIdentityUpdated
    target = NotificationTarget()
    mothers = (NotificationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "notificationMetadataEvent",
        "event": "notification identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification identity updated event",
        "classDescription": "class contained all basic information/functinality of a notification identity updated event"
    }
