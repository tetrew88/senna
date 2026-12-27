"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_processDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessDisabled
    target = ProcessTarget()
