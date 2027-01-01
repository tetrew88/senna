"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightRegistered
    target = UserRightTarget()
    mothers = (UserRightStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "userRightStorageEvent",
        "event": "user right registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right registered event",
        "classDescription": "class contained all basic information/functinality of a user right registered event"
    }
