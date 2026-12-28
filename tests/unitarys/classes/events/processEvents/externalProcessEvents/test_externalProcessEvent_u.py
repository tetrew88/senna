"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessEvent
    target = ExternalProcessTarget()
    mothers = (ProcessEvent,)
    defaultValues = {
        "eventType": "externalProcessEvent",
        "event": "external process event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process event",
        "classDescription": "class contained all basic information/functinality of all external process event of the core"
    }
