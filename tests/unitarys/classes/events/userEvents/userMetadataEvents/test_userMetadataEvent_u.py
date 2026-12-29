"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMetadataEvent
    target = UserTarget()
    mothers = (ClassMetadataEvent, UserEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "userMetadataEvent",
        "event": "user metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user metadata event",
        "classDescription": "class contained all basic information/functinality of a user metadata event"
    }
