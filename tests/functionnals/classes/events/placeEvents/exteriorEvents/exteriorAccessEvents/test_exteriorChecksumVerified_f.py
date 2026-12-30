"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorAccessEvents.exteriorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorChecksumVerified
    target = ExteriorTarget()