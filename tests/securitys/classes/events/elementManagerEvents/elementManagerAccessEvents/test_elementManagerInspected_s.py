"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerAccessEvents.elementManagerInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerInspected
    target = ElementManagerTarget()