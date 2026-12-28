"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessResumed import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessResumed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessResumed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessResumed
    target = SennaProcessTarget()
