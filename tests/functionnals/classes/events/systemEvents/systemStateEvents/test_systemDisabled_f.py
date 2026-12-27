"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemDisabled
    target = SystemTarget()
