"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.invalidEventChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidEventChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidEventChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidEventChecksum
    target = EventTarget()
