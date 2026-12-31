"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerTagAdded
    target = ElementManagerTarget()