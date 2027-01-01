"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationTagsUpdated
    target = NotificationTarget()
    mothers = (NotificationTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "notificationTagsEvent",
        "event": "notification tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification tags updated event",
        "classDescription": "class contained all basic information/functinality of a notification tags updated event"
    }
