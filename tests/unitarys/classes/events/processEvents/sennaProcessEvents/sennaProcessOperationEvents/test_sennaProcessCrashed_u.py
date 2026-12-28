"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessCrashed import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessCrashed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessCrashed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessCrashed
    target = SennaProcessTarget()
    mothers = (ProcessCrashed, SennaProcessOperationEvent)
    defaultValues = {
        "exitCode": 0,
        "processAction": "",
        "eventType": "sennaProcessOperationEvent",
        "event": "senna process crashed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process crashed event",
        "classDescription": "class contained all basic information/functinality of a senna process crashed event"
    }
