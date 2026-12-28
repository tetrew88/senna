"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessTimeToLiveUpdated
    target = ExternalProcessTarget()
    mothers = (ProcessTimeToLiveUpdated, ExternalProcessLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "externalProcessLifeCycleEvent",
        "event": "external process time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process time to live updated event",
        "classDescription": "class contained all basic information/functinality of an external process time to live updated event"
    }
