"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessRestarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessRestarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessRestarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessRestarted
    target = SennaProcessTarget()
