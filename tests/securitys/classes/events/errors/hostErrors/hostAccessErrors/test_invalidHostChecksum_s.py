"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.invalidHostChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidHostChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidHostChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidHostChecksum
    target = HostTarget()
