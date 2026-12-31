"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerLocked
    target = ElementManagerTarget()