"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessLifeCycleEvent
    target = ExternalProcessTarget()
    mothers = (ProcessLifeCycleEvent, ExternalProcessEvent)
    defaultValues = {
        "eventType": "externalProcessLifeCycleEvent",
        "event": "external process life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process life cycle event",
        "classDescription": "class contained all basic information/functinality of an external process life cycle event"
    }
