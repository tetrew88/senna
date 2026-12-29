"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_userLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserLoaded
    target = UserTarget()
    mothers = (UserStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "userStorageEvent",
        "event": "user loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user loaded event",
        "classDescription": "class contained all basic information/functinality of a user loaded event"
    }
