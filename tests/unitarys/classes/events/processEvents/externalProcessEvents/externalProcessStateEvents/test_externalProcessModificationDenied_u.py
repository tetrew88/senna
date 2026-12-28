"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessModificationDenied
    target = ExternalProcessTarget()
    mothers = (ProcessModificationDenied, ExternalProcessStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "externalProcessStateEvent",
        "event": "external process modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of external process modification denied event",
        "classDescription": "class contained all basic information/functinality of an external process modification denied event"
    }
