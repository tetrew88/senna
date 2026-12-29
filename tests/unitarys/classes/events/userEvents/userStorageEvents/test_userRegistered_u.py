"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRegistered
    target = UserTarget()
    mothers = (UserStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "userStorageEvent",
        "event": "user registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user registered event",
        "classDescription": "class contained all basic information/functinality of a user registered event"
    }
