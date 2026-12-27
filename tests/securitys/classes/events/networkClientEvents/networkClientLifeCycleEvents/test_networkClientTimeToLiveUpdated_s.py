"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientTimeToLiveUpdated
    target = NetworkClientTarget()
