"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.failedCheckDomicileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckDomicileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckDomicileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckDomicileChecksum
    target = DomicileTarget()