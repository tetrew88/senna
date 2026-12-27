"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemExpired
    target = SystemTarget()
