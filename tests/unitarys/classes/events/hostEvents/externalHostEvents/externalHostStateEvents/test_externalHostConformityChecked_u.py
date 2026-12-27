"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostConformityChecked
    target = ExternalHostTarget()
    mothers = (HostConformityChecked, ExternalHostStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalHostStateEvent",
        "event": "external host conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host conformity checked event",
        "classDescription": "class contained all basic information/functinality of an external host conformity checked event"
    }
