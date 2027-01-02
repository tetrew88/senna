"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessAccessEvents.personAccessChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessChecksumVerified
    target = PersonAccessTarget()
