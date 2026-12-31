"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerUnlocked
    target = ElementManagerTarget()