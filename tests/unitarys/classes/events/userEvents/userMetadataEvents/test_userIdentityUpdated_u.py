"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserIdentityUpdated
    target = UserTarget()
    mothers = (UserMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "userMetadataEvent",
        "event": "user identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user identity updated event",
        "classDescription": "class contained all basic information/functinality of a user identity updated event"
    }
