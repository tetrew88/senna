"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessLocked
    target = SennaProcessTarget()
