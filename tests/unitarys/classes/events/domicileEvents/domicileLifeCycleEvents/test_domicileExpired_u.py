"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileExpired
    target = DomicileTarget()
    mothers = (DomicileLifeCycleEvent,)
    defaultValues = {
        "eventType": "domicileLifeCycleEvent",
        "event": "domicile expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile expired event",
        "classDescription": "class contained all basic information/functinality of a domicile expired event"
    }