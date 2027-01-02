"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonInitialized
    target = PersonTarget()
