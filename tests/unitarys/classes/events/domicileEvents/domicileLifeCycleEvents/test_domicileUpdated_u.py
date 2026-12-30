"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileUpdated
    target = DomicileTarget()
    mothers = (DomicileLifeCycleEvent,)
    defaultValues = {
        "eventType": "domicileLifeCycleEvent",
        "event": "domicile updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile updated event",
        "classDescription": "class contained all basic information/functinality of a domicile updated event"
    }