"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessModificationDenied
    target = SennaProcessTarget()
