"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_processPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessPriorityChanged
    target = ProcessTarget()
