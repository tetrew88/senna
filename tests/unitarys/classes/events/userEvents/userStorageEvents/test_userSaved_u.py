"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_userSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserSaved
    target = UserTarget()
    mothers = (UserStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "userStorageEvent",
        "event": "user saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user saved event",
        "classDescription": "class contained all basic information/functinality of a user saved event"
    }
