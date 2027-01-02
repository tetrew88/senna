"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessInitialized
    target = PersonAccessTarget()
