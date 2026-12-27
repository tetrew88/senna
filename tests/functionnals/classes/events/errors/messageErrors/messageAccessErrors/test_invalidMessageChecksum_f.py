"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.invalidMessageChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidMessageChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidMessageChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidMessageChecksum
    target = MessageTarget()
