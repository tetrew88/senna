"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightIdentityUpdated
    target = UserRightTarget()
    mothers = (UserRightMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "userRightMetadataEvent",
        "event": "user right identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right identity updated event",
        "classDescription": "class contained all basic information/functinality of a user right identity updated event"
    }
