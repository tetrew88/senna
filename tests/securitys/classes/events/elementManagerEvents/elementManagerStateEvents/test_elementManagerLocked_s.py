"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerLocked
    target = ElementManagerTarget()