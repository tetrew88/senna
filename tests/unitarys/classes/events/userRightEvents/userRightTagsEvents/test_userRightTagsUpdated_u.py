"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightTagsUpdated
    target = UserRightTarget()
    mothers = (UserRightTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "userRightTagsEvent",
        "event": "user right tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right tags updated event",
        "classDescription": "class contained all basic information/functinality of a user right tags updated event"
    }
