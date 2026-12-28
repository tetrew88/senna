"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessUnregistered
    target = SennaProcessTarget()
    mothers = (ProcessUnregistered, SennaProcessStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "sennaProcessStorageEvent",
        "event": "senna process unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process unregistered event",
        "classDescription": "class contained all basic information/functinality of a senna process unregistered event"
    }
