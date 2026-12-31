"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerTagRemoved
    target = ElementManagerTarget()