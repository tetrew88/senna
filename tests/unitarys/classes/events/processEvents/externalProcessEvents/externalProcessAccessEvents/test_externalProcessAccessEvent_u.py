"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessAccessEvents.externalProcessAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessAccessEvent
    target = ExternalProcessTarget()
    mothers = (ProcessAccessEvent, ExternalProcessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "externalProcessAccessEvent",
        "event": "external process access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process access event",
        "classDescription": "class contained all basic information/functinality of an external process access event"
    }
