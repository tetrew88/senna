"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessUnlocked
    target = SennaProcessTarget()
