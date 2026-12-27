"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentPriorityChanged
    target = SystemComponentTarget()
