"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonStateChanged
    target = PersonTarget()
