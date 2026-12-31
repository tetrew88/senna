"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerCloned
    target = ElementManagerTarget()