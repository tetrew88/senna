"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationStorageEvent
    target = ApplicationTarget()
    mothers = (ClassStorageEvent, ApplicationEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "applicationStorageEvent",
        "event": "application storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application storage event",
        "classDescription": "class contained all basic information/functinality of an application storage event"
    }
