"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.invalidNetworkClientChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidNetworkClientChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidNetworkClientChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidNetworkClientChecksum
    target = NetworkClientTarget()
