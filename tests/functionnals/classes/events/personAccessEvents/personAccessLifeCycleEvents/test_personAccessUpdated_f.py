"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessUpdated
    target = PersonAccessTarget()
