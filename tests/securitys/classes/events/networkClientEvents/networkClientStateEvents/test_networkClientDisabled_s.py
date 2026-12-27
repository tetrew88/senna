"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientDisabled
    target = NetworkClientTarget()
