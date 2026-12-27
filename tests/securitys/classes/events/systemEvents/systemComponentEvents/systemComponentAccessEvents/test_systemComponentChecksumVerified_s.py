"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentChecksumVerified
    target = SystemComponentTarget()
