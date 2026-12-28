"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessOperationEvent
    target = ExternalProcessTarget()
    mothers = (ProcessOperationEvent, ExternalProcessEvent)
    defaultValues = {
        "processAction": "",
        "eventType": "externalProcessOperationEvent",
        "event": "external process operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process operation event",
        "classDescription": "class contained all basic information/functinality of all external process operation event of the core"
    }
