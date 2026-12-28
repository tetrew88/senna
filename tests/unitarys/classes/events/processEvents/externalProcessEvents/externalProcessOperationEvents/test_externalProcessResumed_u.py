"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessResumed import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessResumed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessResumed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessResumed
    target = ExternalProcessTarget()
    mothers = (ProcessResumed, ExternalProcessOperationEvent)
    defaultValues = {
        "processAction": "resume",
        "eventType": "externalProcessOperationEvent",
        "event": "external process resumed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process resumed event",
        "classDescription": "class contained all basic information/functinality of an external process resumed event"
    }
