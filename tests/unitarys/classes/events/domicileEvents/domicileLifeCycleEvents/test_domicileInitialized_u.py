"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileInitialized
    target = DomicileTarget()
    mothers = (DomicileLifeCycleEvent,)
    defaultValues = {
        "eventType": "domicileLifeCycleEvent",
        "event": "domicile initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile initialized event",
        "classDescription": "class contained all basic information/functinality of a domicile initialized event"
    }