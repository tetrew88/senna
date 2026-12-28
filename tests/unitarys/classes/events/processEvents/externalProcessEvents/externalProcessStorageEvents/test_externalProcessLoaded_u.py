"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessLoaded
    target = ExternalProcessTarget()
    mothers = (ProcessLoaded, ExternalProcessStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "externalProcessStorageEvent",
        "event": "external process loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process loaded event",
        "classDescription": "class contained all basic information/functinality of an external process loaded event"
    }
