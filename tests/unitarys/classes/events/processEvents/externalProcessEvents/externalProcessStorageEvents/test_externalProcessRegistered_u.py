"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessRegistered
    target = ExternalProcessTarget()
    mothers = (ProcessRegistered, ExternalProcessStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "externalProcessStorageEvent",
        "event": "external process registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process registered event",
        "classDescription": "class contained all basic information/functinality of an external process registered event"
    }
