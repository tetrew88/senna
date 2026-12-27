"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentChecksumVerified
    target = SystemComponentTarget()
