"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightSaved
    target = UserRightTarget()
    mothers = (UserRightStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "userRightStorageEvent",
        "event": "user right saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right saved event",
        "classDescription": "class contained all basic information/functinality of a user right saved event"
    }
