"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationRegistered
    target = ApplicationTarget()
    mothers = (ApplicationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "applicationStorageEvent",
        "event": "application registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application registered event",
        "classDescription": "class contained all basic information/functinality of an application registered event"
    }
