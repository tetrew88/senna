"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_processStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessStateChanged
    target = ProcessTarget()
