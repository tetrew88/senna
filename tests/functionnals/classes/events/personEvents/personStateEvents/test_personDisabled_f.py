"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_personDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonDisabled
    target = PersonTarget()
