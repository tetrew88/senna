"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostAccessEvents.hostChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostChecksumVerified
    target = HostTarget()
