"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostDisabled
    target = ExternalHostTarget()
    mothers = (HostDisabled, ExternalHostStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalHostStateEvent",
        "event": "external host disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host disabled event",
        "classDescription": "class contained all basic information/functinality of an external host disabled event"
    }
