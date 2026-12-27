"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.failedCheckEventChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEventChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEventChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEventChecksum
    target = EventTarget()
