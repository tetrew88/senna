"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessRegistered
    target = SennaProcessTarget()
    mothers = (ProcessRegistered, SennaProcessStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "sennaProcessStorageEvent",
        "event": "senna process registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process registered event",
        "classDescription": "class contained all basic information/functinality of a senna process registered event"
    }
