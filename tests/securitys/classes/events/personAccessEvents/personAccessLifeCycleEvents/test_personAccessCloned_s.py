"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessCloned
    target = PersonAccessTarget()
