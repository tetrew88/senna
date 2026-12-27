"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemInspected
    target = SystemTarget()
