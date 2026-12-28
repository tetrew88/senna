"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessDisabled
    target = ExternalProcessTarget()
    mothers = (ProcessDisabled, ExternalProcessStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalProcessStateEvent",
        "event": "external process disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process disabled event",
        "classDescription": "class contained all basic information/functinality of an external process disabled event"
    }
