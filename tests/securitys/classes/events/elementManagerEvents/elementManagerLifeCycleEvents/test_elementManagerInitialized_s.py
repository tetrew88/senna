"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerInitialized
    target = ElementManagerTarget()