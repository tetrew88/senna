"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.invalidDomicileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidDomicileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidDomicileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidDomicileChecksum
    target = DomicileTarget()