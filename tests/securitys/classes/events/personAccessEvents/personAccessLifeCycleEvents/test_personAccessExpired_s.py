"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessExpired
    target = PersonAccessTarget()
