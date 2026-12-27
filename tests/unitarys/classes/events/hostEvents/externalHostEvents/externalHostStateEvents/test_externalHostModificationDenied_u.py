"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostModificationDenied
    target = ExternalHostTarget()
    mothers = (HostModificationDenied, ExternalHostStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "externalHostStateEvent",
        "event": "external host modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of external host modification denied event",
        "classDescription": "class contained all basic information/functinality of an external host modification denied event"
    }
