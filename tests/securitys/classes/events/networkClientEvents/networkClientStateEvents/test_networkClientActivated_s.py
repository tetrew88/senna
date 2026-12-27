"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientActivated
    target = NetworkClientTarget()
