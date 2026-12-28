"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessUnlocked
    target = SennaProcessTarget()
