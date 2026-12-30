"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileLoaded
    target = DomicileTarget()
    mothers = (DomicileStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "domicileStorageEvent",
        "event": "domicile loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile loaded event",
        "classDescription": "class contained all basic information/functinality of a domicile loaded event"
    }