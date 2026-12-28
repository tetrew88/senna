"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationLoaded
    target = ApplicationTarget()
    mothers = (ApplicationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "applicationStorageEvent",
        "event": "application loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application loaded event",
        "classDescription": "class contained all basic information/functinality of an application loaded event"
    }
