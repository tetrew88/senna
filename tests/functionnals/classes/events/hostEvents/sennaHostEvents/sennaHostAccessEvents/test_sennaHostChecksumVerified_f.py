"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostAccessEvents.sennaHostChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostChecksumVerified
    target = SennaHostTarget()
