"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileAccessEvents.domicileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileChecksumVerified
    target = DomicileTarget()