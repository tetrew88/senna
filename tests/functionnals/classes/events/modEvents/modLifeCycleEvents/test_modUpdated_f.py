"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModUpdated
    target = ModTarget()
