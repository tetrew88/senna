"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessActivated
    target = ExternalProcessTarget()
    mothers = (ProcessActivated, ExternalProcessStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalProcessStateEvent",
        "event": "external process activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process activated event",
        "classDescription": "class contained all basic information/functinality of an external process activated event"
    }
