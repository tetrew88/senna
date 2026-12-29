"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserCreated
    target = UserTarget()
    mothers = (UserLifeCycleEvent,)
    defaultValues = {
        "eventType": "userLifeCycleEvent",
        "event": "user created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user created event",
        "classDescription": "class contained all basic information/functinality of a user created event"
    }
