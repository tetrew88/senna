"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemChecksumVerified
    target = OperatingSystemTarget()
