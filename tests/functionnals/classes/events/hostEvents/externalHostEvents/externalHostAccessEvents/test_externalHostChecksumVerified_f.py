"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostAccessEvents.externalHostChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostChecksumVerified
    target = ExternalHostTarget()
