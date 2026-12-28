"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessConformityChecked
    target = SennaProcessTarget()
