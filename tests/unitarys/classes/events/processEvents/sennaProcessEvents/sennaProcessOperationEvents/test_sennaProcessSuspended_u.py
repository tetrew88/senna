"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessSuspended import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessSuspended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessSuspended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessSuspended
    target = SennaProcessTarget()
    mothers = (ProcessSuspended, SennaProcessOperationEvent)
    defaultValues = {
        "processAction": "suspend",
        "eventType": "sennaProcessOperationEvent",
        "event": "senna process suspended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process suspended event",
        "classDescription": "class contained all basic information/functinality of a senna process suspended event"
    }
