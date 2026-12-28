"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessUnregistered
    target = ExternalProcessTarget()
    mothers = (ProcessUnregistered, ExternalProcessStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "externalProcessStorageEvent",
        "event": "external process unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process unregistered event",
        "classDescription": "class contained all basic information/functinality of an external process unregistered event"
    }
