"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessTimeToLiveResetted
    target = ExternalProcessTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ProcessTimeToLiveResetted, ExternalProcessTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "externalProcessLifeCycleEvent",
        "event": "external process time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an external process time to live resetted event"
    }
