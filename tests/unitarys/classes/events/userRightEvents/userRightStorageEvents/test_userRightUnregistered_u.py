"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightUnregistered
    target = UserRightTarget()
    mothers = (UserRightStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "userRightStorageEvent",
        "event": "user right unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right unregistered event",
        "classDescription": "class contained all basic information/functinality of a user right unregistered event"
    }
