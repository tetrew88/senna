"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightDescriptionUpdated
    target = UserRightTarget()
    mothers = (UserRightMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "userRightMetadataEvent",
        "event": "user right description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right description updated event",
        "classDescription": "class contained all basic information/functinality of a user right description updated event"
    }
