"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.failedCheckDomicileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckDomicileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckDomicileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckDomicileChecksum
    target = DomicileTarget()