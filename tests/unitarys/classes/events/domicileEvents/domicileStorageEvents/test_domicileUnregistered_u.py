"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileUnregistered
    target = DomicileTarget()
    mothers = (DomicileStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "domicileStorageEvent",
        "event": "domicile unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile unregistered event",
        "classDescription": "class contained all basic information/functinality of a domicile unregistered event"
    }