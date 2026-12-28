"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationAccessEvents.applicationChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationChecksumVerified
    target = ApplicationTarget()
