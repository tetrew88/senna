"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.failedCheckDomicileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckDomicileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckDomicileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckDomicileEquality
    target = DomicileTarget()