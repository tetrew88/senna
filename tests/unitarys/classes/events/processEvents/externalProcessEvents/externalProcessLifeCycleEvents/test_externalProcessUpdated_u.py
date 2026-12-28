"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessUpdated
    target = ExternalProcessTarget()
    mothers = (ProcessUpdated, ExternalProcessLifeCycleEvent)
    defaultValues = {
        "eventType": "externalProcessLifeCycleEvent",
        "event": "external process updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process updated event",
        "classDescription": "class contained all basic information/functinality of an external process updated event"
    }
