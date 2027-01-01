"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationSourceNameUpdated
    target = NotificationTarget()
    mothers = (NotificationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "notificationMetadataEvent",
        "event": "notification source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification source name updated event",
        "classDescription": "class contained all basic information/functinality of a notification source name updated event"
    }
