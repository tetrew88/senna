"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemChecksumVerified
    target = OperatingSystemTarget()
