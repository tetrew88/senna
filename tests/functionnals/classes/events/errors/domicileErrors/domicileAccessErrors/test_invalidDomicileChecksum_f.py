"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.invalidDomicileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidDomicileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidDomicileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidDomicileChecksum
    target = DomicileTarget()