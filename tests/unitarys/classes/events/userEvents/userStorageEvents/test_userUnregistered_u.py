"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_userUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserUnregistered
    target = UserTarget()
    mothers = (UserStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "userStorageEvent",
        "event": "user unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user unregistered event",
        "classDescription": "class contained all basic information/functinality of a user unregistered event"
    }
