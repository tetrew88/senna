"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modDeactivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modDeactivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModDeactivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModDeactivated
    target = ModTarget()
