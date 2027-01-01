"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightExtraDataUpdated
    target = UserRightTarget()
    mothers = (UserRightMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "userRightMetadataEvent",
        "event": "user right extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right extra data updated event",
        "classDescription": "class contained all basic information/functinality of a user right extra data updated event"
    }
