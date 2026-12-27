"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemCloned
    target = SystemTarget()
