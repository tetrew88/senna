"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.invalidEventChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEventChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEventChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEventChecksum
    target = EventTarget()
