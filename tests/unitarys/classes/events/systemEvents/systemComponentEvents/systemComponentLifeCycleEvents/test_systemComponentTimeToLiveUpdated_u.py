"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentTimeToLiveUpdated
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "systemComponentLifeCycleEvent",
        "event": "system component time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component time to live updated event",
        "classDescription": "class contained all basic information/functinality of a system component time to live updated event"
    }
