"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessCrashed import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessCrashed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessCrashed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessCrashed
    target = ExternalProcessTarget()
    mothers = (ProcessCrashed, ExternalProcessOperationEvent)
    defaultValues = {
        "exitCode": 0,
        "processAction": "",
        "eventType": "externalProcessOperationEvent",
        "event": "external process crashed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process crashed event",
        "classDescription": "class contained all basic information/functinality of an external process crashed event"
    }
