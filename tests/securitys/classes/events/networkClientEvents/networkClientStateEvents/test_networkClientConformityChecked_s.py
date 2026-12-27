"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientConformityChecked
    target = NetworkClientTarget()
