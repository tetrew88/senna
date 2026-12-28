"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessStopped
    target = ExternalProcessTarget()
    mothers = (ProcessStopped, ExternalProcessOperationEvent)
    defaultValues = {
        "processAction": "stop",
        "eventType": "externalProcessOperationEvent",
        "event": "external process stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process stopped event",
        "classDescription": "class contained all basic information/functinality of an external process stopped event"
    }
