"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.failedCheckEventChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEventChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEventChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEventChecksum
    target = EventTarget()
