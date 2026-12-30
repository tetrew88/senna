"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileLifeCycleEvent
    target = DomicileTarget()