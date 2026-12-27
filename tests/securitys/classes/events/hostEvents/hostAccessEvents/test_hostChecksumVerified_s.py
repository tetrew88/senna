"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostAccessEvents.hostChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostChecksumVerified
    target = HostTarget()
