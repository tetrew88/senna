"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.failedCheckDomicileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckDomicileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckDomicileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckDomicileDiff
    target = DomicileTarget()