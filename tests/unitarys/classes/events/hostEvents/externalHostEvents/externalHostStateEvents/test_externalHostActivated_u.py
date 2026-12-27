"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostActivated
    target = ExternalHostTarget()
    mothers = (HostActivated, ExternalHostStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalHostStateEvent",
        "event": "external host activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host activated event",
        "classDescription": "class contained all basic information/functinality of an external host activated event"
    }
