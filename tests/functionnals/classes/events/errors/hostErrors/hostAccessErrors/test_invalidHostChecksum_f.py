"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.invalidHostChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidHostChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidHostChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidHostChecksum
    target = HostTarget()
