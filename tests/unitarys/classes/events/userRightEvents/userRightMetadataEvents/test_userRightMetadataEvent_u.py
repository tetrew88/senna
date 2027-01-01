"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightMetadataEvent
    target = UserRightTarget()
    mothers = (ClassMetadataEvent, UserRightEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "userRightMetadataEvent",
        "event": "user right metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right metadata event",
        "classDescription": "class contained all basic information/functinality of a user right metadata event"
    }
