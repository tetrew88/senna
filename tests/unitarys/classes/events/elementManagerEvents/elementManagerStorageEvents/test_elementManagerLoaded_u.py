"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerLoaded
    target = ElementManagerTarget()
    mothers = (ElementManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "elementManagerStorageEvent",
        "event": "element manager loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager loaded event",
        "classDescription": "class contained all basic information/functinality of an element manager loaded event"
    }