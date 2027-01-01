"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busAccessEvents.busChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_busChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusChecksumVerified
    target = BusTarget()
