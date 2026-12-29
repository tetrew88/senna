"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserUpdated
    target = UserTarget()
    mothers = (UserLifeCycleEvent,)
    defaultValues = {
        "eventType": "userLifeCycleEvent",
        "event": "user updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user updated event",
        "classDescription": "class contained all basic information/functinality of a user updated event"
    }
