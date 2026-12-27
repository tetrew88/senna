"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientAccessEvents.networkClientChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientChecksumVerified
    target = NetworkClientTarget()
