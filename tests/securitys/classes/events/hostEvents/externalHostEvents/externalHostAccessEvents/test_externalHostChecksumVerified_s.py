"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostAccessEvents.externalHostChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostChecksumVerified
    target = ExternalHostTarget()
