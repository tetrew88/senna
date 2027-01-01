"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightUpdated
    target = UserRightTarget()
    mothers = (UserRightLifeCycleEvent,)
    defaultValues = {
        "eventType": "userRightLifeCycleEvent",
        "event": "user right updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right updated event",
        "classDescription": "class contained all basic information/functinality of a user right updated event"
    }
