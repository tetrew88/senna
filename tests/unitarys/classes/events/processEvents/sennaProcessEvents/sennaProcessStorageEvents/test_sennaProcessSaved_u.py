"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessSaved
    target = SennaProcessTarget()
    mothers = (ProcessSaved, SennaProcessStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "sennaProcessStorageEvent",
        "event": "senna process saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process saved event",
        "classDescription": "class contained all basic information/functinality of a senna process saved event"
    }
