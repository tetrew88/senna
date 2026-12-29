"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modDiscovered import *
from tests.commons.commonTargetEventTests_f import *

class Test_modDiscovered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModDiscovered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModDiscovered
    target = ModTarget()
