"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationDescriptionUpdated
    target = NotificationTarget()
    mothers = (NotificationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "notificationMetadataEvent",
        "event": "notification description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification description updated event",
        "classDescription": "class contained all basic information/functinality of a notification description updated event"
    }
