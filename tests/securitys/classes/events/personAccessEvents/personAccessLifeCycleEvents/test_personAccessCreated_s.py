"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessCreated
    target = PersonAccessTarget()
