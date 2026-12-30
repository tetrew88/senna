"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileLifeCycleEvent
    target = DomicileTarget()
    mothers = (ClassLifeCycleEvent, DomicileEvent)
    defaultValues = {
        "eventType": "domicileLifeCycleEvent",
        "event": "domicile life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile life cycle event",
        "classDescription": "class contained all basic information/functinality of a domicile life cycle event"
    }