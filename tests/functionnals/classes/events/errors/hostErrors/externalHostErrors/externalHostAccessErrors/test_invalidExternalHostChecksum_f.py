"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.invalidExternalHostChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidExternalHostChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidExternalHostChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidExternalHostChecksum
    target = ExternalHostTarget()
