"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileAccessEvents.domicileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileChecksumVerified
    target = DomicileTarget()