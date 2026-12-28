"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessConformityChecked
    target = ExternalProcessTarget()
    mothers = (ProcessConformityChecked, ExternalProcessStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalProcessStateEvent",
        "event": "external process conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process conformity checked event",
        "classDescription": "class contained all basic information/functinality of an external process conformity checked event"
    }
