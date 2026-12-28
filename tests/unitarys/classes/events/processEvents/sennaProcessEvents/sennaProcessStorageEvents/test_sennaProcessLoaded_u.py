"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessLoaded
    target = SennaProcessTarget()
    mothers = (ProcessLoaded, SennaProcessStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "sennaProcessStorageEvent",
        "event": "senna process loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process loaded event",
        "classDescription": "class contained all basic information/functinality of a senna process loaded event"
    }
