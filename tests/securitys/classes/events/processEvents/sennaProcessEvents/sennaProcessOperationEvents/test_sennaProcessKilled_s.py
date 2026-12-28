"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessKilled import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessKilled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessKilled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessKilled
    target = SennaProcessTarget()
