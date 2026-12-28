"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessRestarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessRestarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessRestarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessRestarted
    target = ExternalProcessTarget()
    mothers = (ProcessRestarted, ExternalProcessOperationEvent)
    defaultValues = {
        "oldProcessPid": -1,
        "processAction": "restart",
        "eventType": "externalProcessOperationEvent",
        "event": "external process restarted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process restarted event",
        "classDescription": "class contained all basic information/functinality of an external process restarted event"
    }
