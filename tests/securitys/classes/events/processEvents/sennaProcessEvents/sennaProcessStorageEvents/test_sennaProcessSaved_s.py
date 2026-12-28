"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessSaved
    target = SennaProcessTarget()
