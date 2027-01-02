"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonLocked
    target = PersonTarget()
