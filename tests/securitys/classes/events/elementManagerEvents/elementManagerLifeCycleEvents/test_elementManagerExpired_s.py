"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerExpired
    target = ElementManagerTarget()