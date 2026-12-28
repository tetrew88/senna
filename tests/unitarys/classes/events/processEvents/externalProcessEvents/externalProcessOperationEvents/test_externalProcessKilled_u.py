"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessKilled import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessKilled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessKilled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessKilled
    target = ExternalProcessTarget()
    mothers = (ProcessKilled, ExternalProcessOperationEvent)
    defaultValues = {
        "processAction": "kill",
        "eventType": "externalProcessOperationEvent",
        "event": "external process killed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process killed event",
        "classDescription": "class contained all basic information/functinality of an external process killed event"
    }
