"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.invalidExternalHostChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidExternalHostChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidExternalHostChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidExternalHostChecksum
    target = ExternalHostTarget()
