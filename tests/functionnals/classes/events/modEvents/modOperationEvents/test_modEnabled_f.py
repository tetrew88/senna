"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modEnabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_modEnabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModEnabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModEnabled
    target = ModTarget()
