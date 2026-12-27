"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemPriorityChanged
    target = SystemTarget()
