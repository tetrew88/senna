"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerTagAdded
    target = ElementManagerTarget()