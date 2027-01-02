"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessPriorityChanged
    target = PersonAccessTarget()
