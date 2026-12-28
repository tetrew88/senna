"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModCreated
    target = ModTarget()
