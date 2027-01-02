"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessUpdated
    target = PersonAccessTarget()
