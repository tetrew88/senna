"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerTagRemoved
    target = ElementManagerTarget()