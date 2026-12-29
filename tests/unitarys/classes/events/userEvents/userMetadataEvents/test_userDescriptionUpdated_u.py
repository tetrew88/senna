"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserDescriptionUpdated
    target = UserTarget()
    mothers = (UserMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "userMetadataEvent",
        "event": "user description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user description updated event",
        "classDescription": "class contained all basic information/functinality of a user description updated event"
    }
