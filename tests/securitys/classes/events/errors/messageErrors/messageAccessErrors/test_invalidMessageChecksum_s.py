"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.invalidMessageChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidMessageChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidMessageChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidMessageChecksum
    target = MessageTarget()
