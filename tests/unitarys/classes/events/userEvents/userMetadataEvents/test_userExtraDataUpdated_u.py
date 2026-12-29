"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserExtraDataUpdated
    target = UserTarget()
    mothers = (UserMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "userMetadataEvent",
        "event": "user extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user extra data updated event",
        "classDescription": "class contained all basic information/functinality of a user extra data updated event"
    }
