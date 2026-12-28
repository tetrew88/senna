"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessInitialized
    target = ExternalProcessTarget()
    mothers = (ProcessInitialized, ExternalProcessLifeCycleEvent)
    defaultValues = {
        "eventType": "externalProcessLifeCycleEvent",
        "event": "external process initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process initialized event",
        "classDescription": "class contained all basic information/functinality of an external process initialized event"
    }
