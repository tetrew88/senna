"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.failedCheckDomicileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckDomicileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckDomicileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckDomicileEquality
    target = DomicileTarget()