"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerCloned
    target = ElementManagerTarget()