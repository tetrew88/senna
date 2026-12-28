"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessSaved
    target = ExternalProcessTarget()
    mothers = (ProcessSaved, ExternalProcessStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "externalProcessStorageEvent",
        "event": "external process saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process saved event",
        "classDescription": "class contained all basic information/functinality of an external process saved event"
    }
