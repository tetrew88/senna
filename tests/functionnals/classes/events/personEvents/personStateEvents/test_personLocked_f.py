"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonLocked
    target = PersonTarget()
