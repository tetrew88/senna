"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightStorageEvent
    target = UserRightTarget()
    mothers = (ClassStorageEvent, UserRightEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "userRightStorageEvent",
        "event": "user right storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right storage event",
        "classDescription": "class contained all basic information/functinality of a user right storage event"
    }
