"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_modRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModRemoved
    target = ModTarget()
