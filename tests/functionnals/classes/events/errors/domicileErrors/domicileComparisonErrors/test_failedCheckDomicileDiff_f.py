"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.failedCheckDomicileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckDomicileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckDomicileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckDomicileDiff
    target = DomicileTarget()