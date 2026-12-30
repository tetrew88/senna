"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileInitialized
    target = DomicileTarget()