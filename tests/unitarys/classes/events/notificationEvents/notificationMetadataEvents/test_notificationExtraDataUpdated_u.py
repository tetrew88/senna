"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationExtraDataUpdated
    target = NotificationTarget()
    mothers = (NotificationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "notificationMetadataEvent",
        "event": "notification extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification extra data updated event",
        "classDescription": "class contained all basic information/functinality of a notification extra data updated event"
    }
