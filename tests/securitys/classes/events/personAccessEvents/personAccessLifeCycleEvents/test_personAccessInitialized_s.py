"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessInitialized
    target = PersonAccessTarget()
