"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessStorageEvent
    target = SennaProcessTarget()
    mothers = (ProcessStorageEvent, SennaProcessEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "sennaProcessStorageEvent",
        "event": "senna process storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process storage event",
        "classDescription": "class contained all basic information/functinality of a senna process storage event"
    }
