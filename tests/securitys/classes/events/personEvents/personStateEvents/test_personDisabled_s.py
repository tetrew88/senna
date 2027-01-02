"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_personDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonDisabled
    target = PersonTarget()
