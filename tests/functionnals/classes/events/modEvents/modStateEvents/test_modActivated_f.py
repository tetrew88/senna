"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModActivated
    target = ModTarget()
