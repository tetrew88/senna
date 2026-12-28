"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessStorageEvent
    target = ExternalProcessTarget()
    mothers = (ProcessStorageEvent, ExternalProcessEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "externalProcessStorageEvent",
        "event": "external process storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process storage event",
        "classDescription": "class contained all basic information/functinality of an external process storage event"
    }
