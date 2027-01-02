"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessCreated
    target = PersonAccessTarget()
