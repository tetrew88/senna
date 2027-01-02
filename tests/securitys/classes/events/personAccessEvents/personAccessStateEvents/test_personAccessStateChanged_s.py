"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessStateChanged
    target = PersonAccessTarget()
