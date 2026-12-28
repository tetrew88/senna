"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessPriorityChanged
    target = SennaProcessTarget()
