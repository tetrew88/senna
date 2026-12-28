"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessStateChanged
    target = SennaProcessTarget()
