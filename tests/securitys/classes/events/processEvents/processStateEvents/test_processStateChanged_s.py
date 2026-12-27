"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_processStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessStateChanged
    target = ProcessTarget()
