"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientUpdated
    target = NetworkClientTarget()
