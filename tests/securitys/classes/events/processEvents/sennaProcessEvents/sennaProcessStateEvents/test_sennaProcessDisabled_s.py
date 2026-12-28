"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessDisabled
    target = SennaProcessTarget()
