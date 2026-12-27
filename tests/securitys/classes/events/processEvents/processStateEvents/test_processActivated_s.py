"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessActivated
    target = ProcessTarget()
