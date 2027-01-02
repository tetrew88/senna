"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessDisabled
    target = PersonAccessTarget()
