"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationUnregistered
    target = ApplicationTarget()
    mothers = (ApplicationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "applicationStorageEvent",
        "event": "application unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application unregistered event",
        "classDescription": "class contained all basic information/functinality of an application unregistered event"
    }
