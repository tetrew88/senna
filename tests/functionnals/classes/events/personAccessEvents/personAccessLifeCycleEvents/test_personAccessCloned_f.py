"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessCloned
    target = PersonAccessTarget()
