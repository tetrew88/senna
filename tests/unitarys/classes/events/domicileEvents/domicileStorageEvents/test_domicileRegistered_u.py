"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileRegistered
    target = DomicileTarget()
    mothers = (DomicileStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "domicileStorageEvent",
        "event": "domicile registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile registered event",
        "classDescription": "class contained all basic information/functinality of a domicile registered event"
    }