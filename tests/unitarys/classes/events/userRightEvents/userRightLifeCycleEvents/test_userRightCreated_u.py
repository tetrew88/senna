"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightCreated
    target = UserRightTarget()
    mothers = (UserRightLifeCycleEvent,)
    defaultValues = {
        "eventType": "userRightLifeCycleEvent",
        "event": "user right created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right created event",
        "classDescription": "class contained all basic information/functinality of a user right created event"
    }
