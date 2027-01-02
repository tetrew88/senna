"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonInitialized
    target = PersonTarget()
