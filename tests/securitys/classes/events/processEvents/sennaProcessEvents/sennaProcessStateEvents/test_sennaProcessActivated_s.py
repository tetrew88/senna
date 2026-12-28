"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessActivated
    target = SennaProcessTarget()
