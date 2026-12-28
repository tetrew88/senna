"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessCreated
    target = ExternalProcessTarget()
    mothers = (ProcessCreated, ExternalProcessLifeCycleEvent)
    defaultValues = {
        "eventType": "externalProcessLifeCycleEvent",
        "event": "external process created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process created event",
        "classDescription": "class contained all basic information/functinality of an external process created event"
    }
