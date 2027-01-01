"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightLoaded
    target = UserRightTarget()
    mothers = (UserRightStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "userRightStorageEvent",
        "event": "user right loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right loaded event",
        "classDescription": "class contained all basic information/functinality of a user right loaded event"
    }
