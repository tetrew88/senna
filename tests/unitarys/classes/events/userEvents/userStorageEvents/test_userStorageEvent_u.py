"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserStorageEvent
    target = UserTarget()
    mothers = (ClassStorageEvent, UserEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "userStorageEvent",
        "event": "user storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user storage event",
        "classDescription": "class contained all basic information/functinality of a user storage event"
    }
