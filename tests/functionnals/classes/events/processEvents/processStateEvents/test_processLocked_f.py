"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessLocked
    target = ProcessTarget()
