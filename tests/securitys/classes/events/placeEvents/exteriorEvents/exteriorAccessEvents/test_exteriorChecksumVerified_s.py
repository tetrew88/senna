"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorAccessEvents.exteriorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorChecksumVerified
    target = ExteriorTarget()