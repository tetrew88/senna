"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessAccessEvents.externalProcessInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessInspected
    target = ExternalProcessTarget()
    mothers = (ProcessInspected, ExternalProcessAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "externalProcessAccessEvent",
        "event": "external process inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process inspected event",
        "classDescription": "class contained all basic information/functinality of an external process inspected event"
    }
