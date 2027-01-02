"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.failedCheckPersonChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonChecksum
    target = PersonTarget()
