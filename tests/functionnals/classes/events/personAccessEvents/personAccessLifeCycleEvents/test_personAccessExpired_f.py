"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessExpired
    target = PersonAccessTarget()
