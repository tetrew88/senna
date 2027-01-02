"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessOperationEvents.personAccessChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessChanged
    target = PersonAccessTarget()
