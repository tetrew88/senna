"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserTagsUpdated
    target = UserTarget()
    mothers = (UserTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "userTagsEvent",
        "event": "user tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user tags updated event",
        "classDescription": "class contained all basic information/functinality of a user tags updated event"
    }
