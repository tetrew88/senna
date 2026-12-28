"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessAccessEvents.sennaProcessChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessChecksumVerified
    target = SennaProcessTarget()
