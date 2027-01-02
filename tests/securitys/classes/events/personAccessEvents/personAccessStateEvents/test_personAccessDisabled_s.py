"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessDisabled
    target = PersonAccessTarget()
