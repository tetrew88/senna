"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileTimeToLiveUpdated
    target = DomicileTarget()
    mothers = (DomicileLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "domicileLifeCycleEvent",
        "event": "domicile time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile time to live updated event",
        "classDescription": "class contained all basic information/functinality of a domicile time to live updated event"
    }