"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessSuspended import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessSuspended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessSuspended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessSuspended
    target = ExternalProcessTarget()
    mothers = (ProcessSuspended, ExternalProcessOperationEvent)
    defaultValues = {
        "processAction": "suspend",
        "eventType": "externalProcessOperationEvent",
        "event": "external process suspended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process suspended event",
        "classDescription": "class contained all basic information/functinality of an external process suspended event"
    }
