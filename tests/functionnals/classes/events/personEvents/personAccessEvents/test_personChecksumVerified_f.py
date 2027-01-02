"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personAccessEvents.personChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_personChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonChecksumVerified
    target = PersonTarget()
