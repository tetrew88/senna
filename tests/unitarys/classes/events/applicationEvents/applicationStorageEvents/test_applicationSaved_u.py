"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationSaved
    target = ApplicationTarget()
    mothers = (ApplicationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "applicationStorageEvent",
        "event": "application saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application saved event",
        "classDescription": "class contained all basic information/functinality of an application saved event"
    }
