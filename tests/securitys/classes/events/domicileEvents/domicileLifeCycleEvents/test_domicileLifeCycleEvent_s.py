"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileLifeCycleEvent
    target = DomicileTarget()