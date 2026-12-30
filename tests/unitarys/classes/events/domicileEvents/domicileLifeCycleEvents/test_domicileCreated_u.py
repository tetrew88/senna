"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileCreated
    target = DomicileTarget()
    mothers = (DomicileLifeCycleEvent,)
    defaultValues = {
        "eventType": "domicileLifeCycleEvent",
        "event": "domicile created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile created event",
        "classDescription": "class contained all basic information/functinality of a domicile created event"
    }