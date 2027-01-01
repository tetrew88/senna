"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightSourceNameUpdated
    target = UserRightTarget()
    mothers = (UserRightMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "userRightMetadataEvent",
        "event": "user right source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right source name updated event",
        "classDescription": "class contained all basic information/functinality of a user right source name updated event"
    }
