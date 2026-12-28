"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessAccessEvents.sennaProcessInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessInspected
    target = SennaProcessTarget()
